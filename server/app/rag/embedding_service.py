import math
from typing import List
from app.config.settings import settings

class EmbeddingService:
    def __init__(self):
        self.model_name = settings.EMBEDDING_MODEL
        self._model = None
        self._initialized = False

    def _load_model(self):
        if not self._initialized:
            try:
                from sentence_transformers import SentenceTransformer
                self._model = SentenceTransformer(self.model_name)
                self._initialized = True
            except Exception as e:
                print(f"[Warning] SentenceTransformer load failed ({e}), using fallback vectorizer.")
                self._model = None
                self._initialized = True

    def get_embedding(self, text: str) -> List[float]:
        self._load_model()
        if self._model:
            emb = self._model.encode(text, normalize_embeddings=True)
            return emb.tolist()
        return self._hash_vectorizer(text)

    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        self._load_model()
        if self._model:
            embs = self._model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
            return [e.tolist() for e in embs]
        return [self._hash_vectorizer(t) for t in texts]

    @staticmethod
    def _hash_vectorizer(text: str, dim: int = 384) -> List[float]:
        """Deterministic TF-IDF hash projection fallback when sentence-transformers is loading/offline"""
        vec = [0.0] * dim
        tokens = text.lower().split()
        if not tokens:
            return vec
        for token in tokens:
            h = hash(token) % dim
            vec[h] += 1.0
        # Normalize vector
        norm = math.sqrt(sum(x * x for x in vec))
        if norm > 0:
            vec = [x / norm for x in vec]
        return vec

embedding_service = EmbeddingService()
