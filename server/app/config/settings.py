import os
import secrets
from typing import List
from pydantic import model_validator
from pydantic_settings import BaseSettings

# Absolute paths anchored to server directory
SERVER_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT_DIR = os.path.dirname(SERVER_DIR)

# Auto-detect db location
default_db_file = os.path.join(SERVER_DIR, "college_rag.db")
if not os.path.exists(default_db_file) and os.path.exists(os.path.join(ROOT_DIR, "college_rag.db")):
    default_db_file = os.path.join(ROOT_DIR, "college_rag.db")

default_db_url = f"sqlite:///{default_db_file.replace(os.sep, '/')}"
default_chroma_dir = os.path.join(SERVER_DIR, "chroma_db")
if not os.path.exists(default_chroma_dir) and os.path.exists(os.path.join(ROOT_DIR, "chroma_db")):
    default_chroma_dir = os.path.join(ROOT_DIR, "chroma_db")

default_upload_dir = os.path.join(SERVER_DIR, "uploads")
if not os.path.exists(default_upload_dir) and os.path.exists(os.path.join(ROOT_DIR, "uploads")):
    default_upload_dir = os.path.join(ROOT_DIR, "uploads")

class Settings(BaseSettings):
    PROJECT_NAME: str = "RAG-Based College Information Assistant"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api"
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Auth
    SECRET_KEY: str = ""
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    ADMIN_EMAIL: str = "admin@college.edu"
    ADMIN_PASSWORD: str = "Admin@12345"
    STUDENT_EMAIL: str = "student@college.edu"
    STUDENT_PASSWORD: str = "Student@12345"

    # Database
    DATABASE_URL: str = default_db_url

    # ChromaDB
    CHROMA_PERSIST_DIRECTORY: str = default_chroma_dir
    CHROMA_COLLECTION_NAME: str = "college_knowledge_base"

    # RAG Settings
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    RETRIEVAL_TOP_K: int = 5
    SIMILARITY_THRESHOLD: float = 0.30

    # LLM Settings
    LLM_PROVIDER: str = "fallback"  # openai, groq, gemini, ollama, fallback
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-1.5-flash"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"

    # Uploads
    UPLOAD_DIR: str = default_upload_dir
    MAX_UPLOAD_SIZE_MB: int = 25
    ALLOWED_EXTENSIONS: str = ".pdf,.docx,.txt"

    @property
    def allowed_extensions_list(self) -> List[str]:
        return [ext.strip().lower() for ext in self.ALLOWED_EXTENSIONS.split(",") if ext.strip()]

    @model_validator(mode="after")
    def ensure_secret_key(self):
        if self.DATABASE_URL.startswith("postgres://"):
            self.DATABASE_URL = self.DATABASE_URL.replace("postgres://", "postgresql://", 1)
        if not self.SECRET_KEY or "change-in-production" in self.SECRET_KEY:
            self.SECRET_KEY = secrets.token_urlsafe(32)
        return self

    class Config:
        env_file = os.path.join(SERVER_DIR, ".env")
        extra = "ignore"

settings = Settings()
