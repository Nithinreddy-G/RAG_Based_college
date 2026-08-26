import os
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings as ChromaSettings
from app.config.settings import settings
from app.rag.text_chunker import TextChunk

class VectorStore:
    def __init__(self):
        os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_PERSIST_DIRECTORY,
            settings=ChromaSettings(anonymized_telemetry=False)
        )
        self.collection = self.client.get_or_create_collection(
            name=settings.CHROMA_COLLECTION_NAME,
            metadata={"hnsw:space": "cosine", "description": "College knowledge base embeddings and chunks"}
        )


    def add_chunks(self, chunks: List[TextChunk], embeddings: List[List[float]]):
        if not chunks:
            return

        ids = [chunk.chunk_id for chunk in chunks]
        documents = [chunk.content for chunk in chunks]
        metadatas = [
            {
                "documentId": chunk.document_id,
                "documentName": chunk.document_name,
                "pageNumber": chunk.page_number,
                "category": chunk.category,
                "department": chunk.department,
                "chunkIndex": chunk.chunk_index,
            }
            for chunk in chunks
        ]

        self.collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

    def delete_document_chunks(self, document_id: str):
        try:
            self.collection.delete(
                where={"documentId": document_id}
            )
        except Exception as e:
            print(f"[VectorStore] Notice on delete document {document_id}: {e}")

    def query(
        self,
        query_embedding: List[float],
        top_k: int = 5,
        category: Optional[str] = None,
        department: Optional[str] = None
    ) -> Dict[str, Any]:
        where_filter = {}
        if category and category.lower() not in ["all", "general", ""]:
            where_filter["category"] = category
        if department and department.lower() not in ["all", ""]:
            where_filter["department"] = department

        kwargs = {
            "query_embeddings": [query_embedding],
            "n_results": top_k,
            "include": ["documents", "metadatas", "distances"]
        }

        if where_filter:
            # If multiple filters, use $and in chroma
            if len(where_filter) > 1:
                kwargs["where"] = {"$and": [{k: v} for k, v in where_filter.items()]}
            else:
                kwargs["where"] = where_filter

        results = self.collection.query(**kwargs)
        return results

    def get_count(self) -> int:
        return self.collection.count()

vector_store = VectorStore()
