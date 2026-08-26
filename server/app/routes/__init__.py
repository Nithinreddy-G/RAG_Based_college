from app.routes.auth import router as auth_router
from app.routes.documents import router as documents_router
from app.routes.chat import router as chat_router
from app.routes.feedback import router as feedback_router
from app.routes.admin import router as admin_router

__all__ = [
    "auth_router",
    "documents_router",
    "chat_router",
    "feedback_router",
    "admin_router",
]
