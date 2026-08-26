from typing import List, Optional
from fastapi import UploadFile, HTTPException, status
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.document import Document
from app.schemas.document import DocumentResponse, DocumentDetailResponse, DocumentUpdateRequest, DocumentStatsResponse
from app.services.document_service import document_service

class DocumentController:
    @staticmethod
    def upload_document(
        file: UploadFile,
        category: str,
        department: str,
        version: str,
        current_user: User,
        db: Session
    ) -> DocumentResponse:
        doc = document_service.upload_and_process(
            file=file,
            category=category,
            department=department,
            version=version,
            user_id=current_user.id,
            db=db
        )
        return DocumentResponse.model_validate(doc)

    @staticmethod
    def list_documents(
        db: Session,
        search: Optional[str] = None,
        category: Optional[str] = None,
        department: Optional[str] = None,
        status: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[DocumentResponse]:
        docs = document_service.get_documents(
            db=db,
            search=search,
            category=category,
            department=department,
            status_filter=status,
            skip=skip,
            limit=limit
        )
        return [DocumentResponse.model_validate(d) for d in docs]

    @staticmethod
    def get_document_by_id(document_id: str, db: Session) -> DocumentDetailResponse:
        doc = document_service.get_document_by_id(document_id, db)
        if not doc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
        return DocumentDetailResponse.model_validate(doc)

    @staticmethod
    def update_document(
        document_id: str,
        req: DocumentUpdateRequest,
        db: Session
    ) -> DocumentResponse:
        doc = document_service.update_document_metadata(
            document_id=document_id,
            category=req.category,
            department=req.department,
            version=req.version,
            db=db
        )
        if not doc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
        return DocumentResponse.model_validate(doc)

    @staticmethod
    def delete_document(document_id: str, db: Session) -> dict:
        success = document_service.delete_document(document_id, db)
        if not success:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
        return {"message": "Document deleted successfully"}

    @staticmethod
    def reprocess_document(document_id: str, db: Session) -> DocumentResponse:
        doc = document_service.reprocess_document(document_id, db)
        if not doc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
        return DocumentResponse.model_validate(doc)

    @staticmethod
    def get_stats(db: Session) -> DocumentStatsResponse:
        stats = document_service.get_statistics(db)
        return DocumentStatsResponse(**stats)

document_controller = DocumentController()
