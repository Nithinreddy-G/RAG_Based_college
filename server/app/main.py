import os
import threading
from contextlib import asynccontextmanager
from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings
from app.config.database import engine, Base, SessionLocal
import app.models  # ensure models are registered
from app.models.user import User
from app.services.auth_service import auth_service
from app.routes.auth import router as auth_router
from app.routes.documents import router as documents_router
from app.routes.chat import router as chat_router
from app.routes.feedback import router as feedback_router
from app.routes.admin import router as admin_router


def warm_embedding_model():
    try:
        from app.rag.embedding_service import embedding_service
        embedding_service.get_embedding("ping")
        print(f"[{settings.PROJECT_NAME}] Embedding model warm & ready.")
    except Exception as e:
        print(f"[Embedding Pre-warm Notice] {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Ensure upload directories and create DB tables
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
    Base.metadata.create_all(bind=engine)

    # Warm the model without blocking lightweight endpoints such as login.
    threading.Thread(target=warm_embedding_model, daemon=True).start()


    # Auto-seed default admin & student if not existing
    db = SessionLocal()
    try:
        admin_email = settings.ADMIN_EMAIL.strip().lower()
        student_email = settings.STUDENT_EMAIL.strip().lower()

        admin = db.query(User).filter(User.email == admin_email).first()
        if not admin:
            admin = User(
                name="System Administrator",
                email=admin_email,
                passwordHash=auth_service.get_password_hash(settings.ADMIN_PASSWORD),
                role="admin"
            )
            db.add(admin)
            print(f"[AutoSeed] Created default Admin: {admin_email}")

        student = db.query(User).filter(User.email == student_email).first()
        if not student:
            student = User(
                name="Alex Johnson",
                email=student_email,
                passwordHash=auth_service.get_password_hash(settings.STUDENT_PASSWORD),
                role="student"
            )
            db.add(student)
            print(f"[AutoSeed] Created default Student: {student_email}")

        db.commit()
    except Exception as e:
        print(f"[AutoSeed Warning] {e}")
        db.rollback()
    finally:
        db.close()

    print(f"[{settings.PROJECT_NAME}] Server initialized & ready.")
    yield
    print(f"[{settings.PROJECT_NAME}] Server shutdown.")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="RAG-Based College Information Assistant Backend API",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers under /api
api_prefix = settings.API_V1_STR

@app.get(f"{api_prefix}/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "llmProvider": settings.LLM_PROVIDER
    }

app.include_router(auth_router, prefix=api_prefix)
app.include_router(documents_router, prefix=api_prefix)
app.include_router(chat_router, prefix=api_prefix)
app.include_router(feedback_router, prefix=api_prefix)
app.include_router(admin_router, prefix=api_prefix)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=True)
