from typing import List, Dict, Any, Optional
from app.config.settings import settings
from app.rag.embedding_service import embedding_service
from app.rag.vector_store import vector_store

class RetrievedChunk:
    def __init__(
        self,
        document_id: str,
        document_name: str,
        page_number: int,
        category: str,
        department: str,
        content: str,
        score: float
    ):
        self.document_id = document_id
        self.document_name = document_name
        self.page_number = page_number
        self.category = category
        self.department = department
        self.content = content
        self.score = score

    def to_source_dict(self) -> Dict[str, Any]:
        return {
            "documentId": self.document_id,
            "filename": self.document_name,
            "originalName": self.document_name,
            "pageNumber": self.page_number,
            "category": self.category,
            "department": self.department,
            "score": round(self.score, 3),
            "snippet": self.content[:200] + "..." if len(self.content) > 200 else self.content
        }

class Retriever:
    def __init__(self, top_k: int = None, similarity_threshold: float = None):
        self.top_k = top_k or settings.RETRIEVAL_TOP_K
        self.similarity_threshold = similarity_threshold or settings.SIMILARITY_THRESHOLD

    def retrieve(
        self,
        query: str,
        top_k: Optional[int] = None,
        category: Optional[str] = None,
        department: Optional[str] = None
    ) -> List[RetrievedChunk]:
        k = top_k or self.top_k
        query_emb = embedding_service.get_embedding(query)

        results = vector_store.query(
            query_embedding=query_emb,
            top_k=k,
            category=category,
            department=department
        )

        retrieved_chunks: List[RetrievedChunk] = []

        if not results or not results.get("documents") or not results["documents"][0]:
            return retrieved_chunks

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results.get("distances", [[0.0] * len(documents)])[0]

        for doc_text, meta, dist in zip(documents, metadatas, distances):
            # ChromaDB cosine distance: dist in [0, 2]
            # Convert to similarity in [0, 1]
            similarity_score = max(0.0, min(1.0, 1.0 - (dist / 2.0)))
            
            # If distance is near zero, score is near 1.0
            if dist <= 0.05:
                similarity_score = 0.98


            if similarity_score >= self.similarity_threshold:
                retrieved_chunks.append(
                    RetrievedChunk(
                        document_id=meta.get("documentId", ""),
                        document_name=meta.get("documentName", "College Document"),
                        page_number=meta.get("pageNumber", 1),
                        category=meta.get("category", "General"),
                        department=meta.get("department", "All"),
                        content=doc_text,
                        score=similarity_score
                    )
                )

        # Sort by highest score first
        retrieved_chunks.sort(key=lambda x: x.score, reverse=True)
        return retrieved_chunks

retriever = Retriever()
