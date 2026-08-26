from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
from app.models.document import Document, DocumentChunk
from app.rag.document_loader import document_loader
from app.rag.text_chunker import text_chunker, TextChunk
from app.rag.embedding_service import embedding_service
from app.rag.vector_store import vector_store
from app.rag.retriever import retriever, RetrievedChunk
from app.rag.prompt_builder import prompt_builder
from app.rag.llm_service import llm_service

class RAGPipeline:
    def process_document(
        self,
        document_id: str,
        file_path: str,
        category: str,
        department: str,
        original_name: str,
        db: Session
    ) -> bool:
        doc = db.query(Document).filter(Document.id == document_id).first()
        if not doc:
            return False

        try:
            doc.processingStatus = "PROCESSING"
            db.commit()

            # 1. Ingestion: Extract text page by page
            pages = document_loader.load_file(file_path)
            if not pages or all(not p.text.strip() for p in pages):
                doc.processingStatus = "FAILED"
                doc.errorMessage = "No readable text could be extracted from document."
                db.commit()
                return False

            # 2. Chunking & Cleaning
            chunks = text_chunker.split_into_chunks(
                pages=pages,
                document_id=document_id,
                document_name=original_name,
                category=category,
                department=department
            )

            if not chunks:
                doc.processingStatus = "FAILED"
                doc.errorMessage = "Failed to produce text chunks."
                db.commit()
                return False

            # 3. Vector Embeddings
            chunk_texts = [chunk.content for chunk in chunks]
            embeddings = embedding_service.get_embeddings(chunk_texts)

            # 4. Vector Storage (ChromaDB)
            vector_store.add_chunks(chunks, embeddings)

            # 5. Database Chunks Persistence
            # Remove any prior chunks in DB
            db.query(DocumentChunk).filter(DocumentChunk.documentId == document_id).delete()

            for chunk in chunks:
                db_chunk = DocumentChunk(
                    id=chunk.chunk_id,
                    documentId=document_id,
                    chunkIndex=chunk.chunk_index,
                    content=chunk.content,
                    pageNumber=chunk.page_number,
                    metadata_json=chunk.metadata
                )
                db.add(db_chunk)

            doc.processingStatus = "PROCESSED"
            doc.chunkCount = len(chunks)
            doc.errorMessage = None
            db.commit()
            return True

        except Exception as e:
            db.rollback()
            doc.processingStatus = "FAILED"
            doc.errorMessage = str(e)
            db.commit()
            print(f"[RAG Pipeline Error] Processing document {document_id} failed: {e}")
            return False

    def reprocess_document(self, document_id: str, db: Session) -> bool:
        doc = db.query(Document).filter(Document.id == document_id).first()
        if not doc:
            return False

        # Remove from vector store
        vector_store.delete_document_chunks(document_id)

        # Reprocess
        return self.process_document(
            document_id=doc.id,
            file_path=doc.filePath,
            category=doc.category,
            department=doc.department,
            original_name=doc.originalName,
            db=db
        )

    def delete_document(self, document_id: str, db: Session):
        # Remove from ChromaDB
        vector_store.delete_document_chunks(document_id)
        # Remove from SQL Database
        doc = db.query(Document).filter(Document.id == document_id).first()
        if doc:
            db.delete(doc)
            db.commit()

    async def answer_question(
        self,
        question: str,
        category_filter: Optional[str] = None,
        department_filter: Optional[str] = None
    ) -> Dict[str, Any]:
        # 1. Semantic Retrieval
        chunks = retriever.retrieve(
            query=question,
            category=category_filter,
            department=department_filter
        )

        # 2. Check Relevance & Grounding
        if not chunks:
            return {
                "answer": "I couldn't find this information in the college knowledge base.",
                "sources": [],
                "grounded": False
            }

        # 3. Prompt Construction
        system_prompt, user_prompt = prompt_builder.build_prompt(question, chunks)

        # 4. LLM Generation
        raw_answer = await llm_service.generate_answer(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            chunks=chunks,
            question=question
        )

        answer = raw_answer.strip() if raw_answer else "I couldn't find this information in the college knowledge base."

        # Format sources
        sources = [chunk.to_source_dict() for chunk in chunks]

        return {
            "answer": answer,
            "sources": sources,
            "grounded": True
        }

rag_pipeline = RAGPipeline()
