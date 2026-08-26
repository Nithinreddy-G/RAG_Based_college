from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.feedback import Feedback
from app.models.message import Message

class FeedbackService:
    def submit_feedback(
        self,
        message_id: str,
        user_id: str,
        rating: str,
        comment: Optional[str],
        db: Session
    ) -> Feedback:
        msg = db.query(Message).filter(Message.id == message_id).first()
        if not msg:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Message not found"
            )

        # Check existing feedback
        existing = db.query(Feedback).filter(
            Feedback.messageId == message_id,
            Feedback.userId == user_id
        ).first()

        if existing:
            existing.rating = rating
            existing.comment = comment
            db.commit()
            db.refresh(existing)
            return existing

        feedback = Feedback(
            messageId=message_id,
            userId=user_id,
            rating=rating,
            comment=comment
        )
        db.add(feedback)
        db.commit()
        db.refresh(feedback)
        return feedback

feedback_service = FeedbackService()
