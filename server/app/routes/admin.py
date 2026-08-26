from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.user import User
from app.models.conversation import Conversation
from app.models.message import Message
from app.schemas.document import DocumentResponse, DocumentStatsResponse
from app.controllers.document_controller import document_controller
from app.services.auth_service import auth_service
from app.services.document_service import document_service

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/dashboard")
def get_admin_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.require_admin)
):
    stats = document_service.get_statistics(db)
    total_users = db.query(User).count()
    total_students = db.query(User).filter(User.role == "student").count()
    total_conversations = db.query(Conversation).count()
    total_messages = db.query(Message).count()

    return {
        **stats,
        "totalUsers": total_users,
        "totalStudents": total_students,
        "totalConversations": total_conversations,
        "totalMessages": total_messages
    }

@router.get("/documents", response_model=List[DocumentResponse])
def get_admin_documents(
    search: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    department: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.require_admin)
):
    return document_controller.list_documents(
        db=db,
        search=search,
        category=category,
        department=department,
        status=status,
        skip=skip,
        limit=limit
    )
