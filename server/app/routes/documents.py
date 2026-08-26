from typing import List, Optional
from fastapi import APIRouter, Depends, UploadFile, File, Form, Query
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.user import User
from app.schemas.document import DocumentResponse, DocumentDetailResponse, DocumentUpdateRequest
from app.controllers.document_controller import document_controller
from app.services.auth_service import auth_service

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.get("", response_model=List[DocumentResponse])
def get_documents(
    search: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    department: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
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

@router.get("/{document_id}", response_model=DocumentDetailResponse)
def get_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    return document_controller.get_document_by_id(document_id, db)

@router.post("/upload", response_model=DocumentResponse)
def upload_document(
    file: UploadFile = File(...),
    category: str = Form("General"),
    department: str = Form("All"),
    version: str = Form("1.0"),
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.require_admin)
):
    return document_controller.upload_document(
        file=file,
        category=category,
        department=department,
        version=version,
        current_user=current_user,
        db=db
    )

@router.put("/{document_id}", response_model=DocumentResponse)
def update_document(
    document_id: str,
    req: DocumentUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.require_admin)
):
    return document_controller.update_document(document_id, req, db)

@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.require_admin)
):
    return document_controller.delete_document(document_id, db)

@router.post("/{document_id}/reprocess", response_model=DocumentResponse)
def reprocess_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.require_admin)
):
    return document_controller.reprocess_document(document_id, db)
