import os
import shutil
import uuid
from typing import List, Optional, Tuple, Dict
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import UploadFile, HTTPException, status
from app.config.settings import settings
from app.models.document import Document, DocumentChunk
from app.rag.rag_pipeline import rag_pipeline

class DocumentService:
    def __init__(self):
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

    def upload_and_process(
        self,
        file: UploadFile,
        category: str,
        department: str,
        version: str,
        user_id: str,
        db: Session
    ) -> Document:
        # Validate extension
        filename = file.filename or "unknown.pdf"
        ext = os.path.splitext(filename)[1].lower()
        if ext not in settings.allowed_extensions_list:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported file format '{ext}'. Allowed: {', '.join(settings.allowed_extensions_list)}"
            )

        # Save to disk
        unique_name = f"{uuid.uuid4().hex}_{filename}"
        file_path = os.path.join(settings.UPLOAD_DIR, unique_name)

        try:
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to save uploaded file: {str(e)}"
            )

        file_size = os.path.getsize(file_path)
        max_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
        if file_size > max_bytes:
            os.remove(file_path)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"File exceeds maximum size limit of {settings.MAX_UPLOAD_SIZE_MB}MB"
            )

        # Create database record
        doc = Document(
            filename=unique_name,
            originalName=filename,
            category=category or "General",
            department=department or "All",
            version=version or "1.0",
            uploadedBy=user_id,
            filePath=file_path,
            fileSize=file_size,
            processingStatus="UPLOADED"
        )
        db.add(doc)
        db.commit()
        db.refresh(doc)

        # Trigger RAG pipeline processing
        rag_pipeline.process_document(
            document_id=doc.id,
            file_path=file_path,
            category=doc.category,
            department=doc.department,
            original_name=doc.originalName,
            db=db
        )

        db.refresh(doc)
        return doc

    def get_documents(
        self,
        db: Session,
        search: Optional[str] = None,
        category: Optional[str] = None,
        department: Optional[str] = None,
        status_filter: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Document]:
        query = db.query(Document)
        if search:
            query = query.filter(Document.originalName.ilike(f"%{search}%"))
        if category and category.lower() not in ["all", ""]:
            query = query.filter(Document.category == category)
        if department and department.lower() not in ["all", ""]:
            query = query.filter(Document.department == department)
        if status_filter and status_filter.lower() not in ["all", ""]:
            query = query.filter(Document.processingStatus == status_filter.upper())

        return query.order_by(Document.createdAt.desc()).offset(skip).limit(limit).all()

    def get_document_by_id(self, document_id: str, db: Session) -> Optional[Document]:
        return db.query(Document).filter(Document.id == document_id).first()

    def update_document_metadata(
        self,
        document_id: str,
        category: Optional[str],
        department: Optional[str],
        version: Optional[str],
        db: Session
    ) -> Optional[Document]:
        doc = self.get_document_by_id(document_id, db)
        if not doc:
            return None

        if category is not None:
            doc.category = category
        if department is not None:
            doc.department = department
        if version is not None:
            doc.version = version

        db.commit()
        db.refresh(doc)

        # Reprocess with updated category/department
        rag_pipeline.reprocess_document(document_id, db)
        return doc

    def delete_document(self, document_id: str, db: Session) -> bool:
        doc = self.get_document_by_id(document_id, db)
        if not doc:
            return False

        # Remove file on disk
        if os.path.exists(doc.filePath):
            try:
                os.remove(doc.filePath)
            except Exception:
                pass

        rag_pipeline.delete_document(document_id, db)
        return True

    def reprocess_document(self, document_id: str, db: Session) -> Optional[Document]:
        doc = self.get_document_by_id(document_id, db)
        if not doc:
            return None
        rag_pipeline.reprocess_document(document_id, db)
        db.refresh(doc)
        return doc

    def get_statistics(self, db: Session) -> Dict:
        total = db.query(Document).count()
        processed = db.query(Document).filter(Document.processingStatus == "PROCESSED").count()
        processing = db.query(Document).filter(Document.processingStatus == "PROCESSING").count()
        failed = db.query(Document).filter(Document.processingStatus == "FAILED").count()
        total_chunks = db.query(DocumentChunk).count()

        # Category breakdown
        cat_rows = db.query(Document.category, func.count(Document.id)).group_by(Document.category).all()
        cat_counts = {cat: count for cat, count in cat_rows if cat}

        # Department breakdown
        dept_rows = db.query(Document.department, func.count(Document.id)).group_by(Document.department).all()
        dept_counts = {dept: count for dept, count in dept_rows if dept}

        return {
            "totalDocuments": total,
            "processedDocuments": processed,
            "processingDocuments": processing,
            "failedDocuments": failed,
            "totalChunks": total_chunks,
            "categoryCounts": cat_counts,
            "departmentCounts": dept_counts
        }

document_service = DocumentService()
