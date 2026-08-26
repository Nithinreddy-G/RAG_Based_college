from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.conversation import Conversation
from app.models.message import Message
from app.models.feedback import Feedback
from app.rag.rag_pipeline import rag_pipeline
from app.schemas.chat import ChatResponse, SourceReference, MessageResponse

class ChatService:
    async def process_chat(
        self,
        user_id: str,
        question: str,
        conversation_id: Optional[str],
        category_filter: Optional[str],
        department_filter: Optional[str],
        db: Session
    ) -> ChatResponse:
        # 1. Retrieve or Create Conversation
        conv = None
        if conversation_id:
            conv = db.query(Conversation).filter(
                Conversation.id == conversation_id,
                Conversation.userId == user_id
            ).first()

        if not conv:
            # Generate short title from question (up to 40 chars)
            title = question.strip()
            if len(title) > 40:
                title = title[:37] + "..."
            conv = Conversation(
                userId=user_id,
                title=title or "New Conversation"
            )
            db.add(conv)
            db.commit()
            db.refresh(conv)

        # 2. Invoke RAG Pipeline
        rag_result = await rag_pipeline.answer_question(
            question=question,
            category_filter=category_filter,
            department_filter=department_filter
        )

        answer = rag_result["answer"]
        sources = rag_result["sources"]
        grounded = rag_result["grounded"]

        # 3. Store Message Record
        msg = Message(
            conversationId=conv.id,
            userId=user_id,
            question=question,
            answer=answer,
            sources=sources
        )
        db.add(msg)
        db.commit()
        db.refresh(msg)

        # Update conversation timestamp
        conv.updatedAt = msg.createdAt
        db.commit()

        source_refs = [
            SourceReference(**s) if isinstance(s, dict) else s for s in sources
        ]

        return ChatResponse(
            conversationId=conv.id,
            messageId=msg.id,
            question=question,
            answer=answer,
            sources=source_refs,
            grounded=grounded,
            createdAt=msg.createdAt
        )

    def get_user_conversations(self, user_id: str, db: Session) -> List[Dict[str, Any]]:
        conversations = db.query(Conversation).filter(
            Conversation.userId == user_id
        ).order_by(Conversation.updatedAt.desc()).all()

        results = []
        for conv in conversations:
            msg_count = db.query(Message).filter(Message.conversationId == conv.id).count()
            results.append({
                "id": conv.id,
                "userId": conv.userId,
                "title": conv.title,
                "createdAt": conv.createdAt,
                "updatedAt": conv.updatedAt,
                "messageCount": msg_count
            })
        return results

    def get_conversation_detail(self, conversation_id: str, user_id: str, db: Session) -> Dict[str, Any]:
        conv = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.userId == user_id
        ).first()

        if not conv:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found"
            )

        messages = db.query(Message).filter(
            Message.conversationId == conv.id
        ).order_by(Message.createdAt.asc()).all()

        formatted_messages = []
        for msg in messages:
            fb = db.query(Feedback).filter(Feedback.messageId == msg.id).first()
            formatted_messages.append({
                "id": msg.id,
                "conversationId": msg.conversationId,
                "userId": msg.userId,
                "question": msg.question,
                "answer": msg.answer,
                "sources": msg.sources or [],
                "createdAt": msg.createdAt,
                "feedback": {
                    "id": fb.id,
                    "rating": fb.rating,
                    "comment": fb.comment
                } if fb else None
            })

        return {
            "id": conv.id,
            "userId": conv.userId,
            "title": conv.title,
            "createdAt": conv.createdAt,
            "updatedAt": conv.updatedAt,
            "messages": formatted_messages
        }

    def delete_conversation(self, conversation_id: str, user_id: str, db: Session) -> bool:
        conv = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.userId == user_id
        ).first()

        if not conv:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found"
            )

        db.delete(conv)
        db.commit()
        return True

chat_service = ChatService()
