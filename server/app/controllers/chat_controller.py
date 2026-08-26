from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
    ConversationResponse,
    ConversationDetailResponse
)
from app.services.chat_service import chat_service

class ChatController:
    @staticmethod
    async def send_chat(req: ChatRequest, current_user: User, db: Session) -> ChatResponse:
        return await chat_service.process_chat(
            user_id=current_user.id,
            question=req.question,
            conversation_id=req.conversationId,
            category_filter=req.categoryFilter,
            department_filter=req.departmentFilter,
            db=db
        )

    @staticmethod
    def get_conversations(current_user: User, db: Session) -> List[ConversationResponse]:
        convs = chat_service.get_user_conversations(current_user.id, db)
        return [ConversationResponse(**c) for c in convs]

    @staticmethod
    def get_conversation_detail(conversation_id: str, current_user: User, db: Session) -> ConversationDetailResponse:
        detail = chat_service.get_conversation_detail(conversation_id, current_user.id, db)
        return ConversationDetailResponse(**detail)

    @staticmethod
    def delete_conversation(conversation_id: str, current_user: User, db: Session) -> dict:
        chat_service.delete_conversation(conversation_id, current_user.id, db)
        return {"message": "Conversation deleted successfully"}

chat_controller = ChatController()
