import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, ForeignKey, Text, Integer, JSON
from sqlalchemy.orm import relationship
from app.config.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    filename = Column(String(255), nullable=False)
    originalName = Column(String(255), nullable=False)
    category = Column(String(100), default="General", nullable=False)
    department = Column(String(100), default="All", nullable=False)
    version = Column(String(50), default="1.0", nullable=False)
    uploadedBy = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    filePath = Column(String(500), nullable=False)
    processingStatus = Column(String(50), default="UPLOADED", nullable=False)  # UPLOADED, PROCESSING, PROCESSED, FAILED
    errorMessage = Column(Text, nullable=True)
    fileSize = Column(Integer, default=0)
    chunkCount = Column(Integer, default=0)
    createdAt = Column(DateTime, default=datetime.utcnow, nullable=False)
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    uploader = relationship("User", back_populates="documents")
    chunks = relationship("DocumentChunk", back_populates="document", cascade="all, delete-orphan")


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    documentId = Column(String(36), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False)
    chunkIndex = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    pageNumber = Column(Integer, default=1)
    metadata_json = Column(JSON, default=dict)

    # Relationships
    document = relationship("Document", back_populates="chunks")
