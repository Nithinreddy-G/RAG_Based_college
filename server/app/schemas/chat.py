from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class SourceReference(BaseModel):
    documentId: str
    filename: str
    originalName: Optional[str] = None
    pageNumber: int
    category: Optional[str] = "General"
    department: Optional[str] = "All"
    score: float
    snippet: str

class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1)
    conversationId: Optional[str] = None
    categoryFilter: Optional[str] = None
    departmentFilter: Optional[str] = None

class FeedbackInMessage(BaseModel):
    id: str
    rating: str
    comment: Optional[str] = None

    class Config:
        from_attributes = True

class MessageResponse(BaseModel):
    id: str
    conversationId: str
    userId: str
    question: str
    answer: str
    sources: List[SourceReference] = []
    createdAt: datetime
    feedback: Optional[FeedbackInMessage] = None

    class Config:
        from_attributes = True

class ChatResponse(BaseModel):
    conversationId: str
    messageId: str
    question: str
    answer: str
    sources: List[SourceReference] = []
    grounded: bool = True
    createdAt: datetime

class ConversationResponse(BaseModel):
    id: str
    userId: str
    title: str
    createdAt: datetime
    updatedAt: datetime
    messageCount: Optional[int] = 0

    class Config:
        from_attributes = True

class ConversationDetailResponse(BaseModel):
    id: str
    userId: str
    title: str
    createdAt: datetime
    updatedAt: datetime
    messages: List[MessageResponse] = []

    class Config:
        from_attributes = True
