from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.user import User
from app.schemas.feedback import FeedbackCreateRequest, FeedbackResponse
from app.services.feedback_service import feedback_service
from app.services.auth_service import auth_service

router = APIRouter(prefix="/feedback", tags=["Feedback"])

@router.post("", response_model=FeedbackResponse)
def submit_feedback(
    req: FeedbackCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_user)
):
    fb = feedback_service.submit_feedback(
        message_id=req.messageId,
        user_id=current_user.id,
        rating=req.rating,
        comment=req.comment,
        db=db
    )
    return FeedbackResponse.model_validate(fb)
