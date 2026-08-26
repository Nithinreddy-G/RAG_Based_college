from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class FeedbackCreateRequest(BaseModel):
    messageId: str
    rating: str = Field(..., description="'helpful' (👍) or 'not_helpful' (👎)")
    comment: Optional[str] = None

class FeedbackResponse(BaseModel):
    id: str
    messageId: str
    userId: str
    rating: str
    comment: Optional[str] = None
    createdAt: datetime

    class Config:
        from_attributes = True
