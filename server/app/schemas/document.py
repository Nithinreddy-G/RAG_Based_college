from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class DocumentChunkResponse(BaseModel):
    id: str
    chunkIndex: int
    content: str
    pageNumber: int
    metadata_json: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True

class DocumentResponse(BaseModel):
    id: str
    filename: str
    originalName: str
    category: str
    department: str
    version: str
    uploadedBy: Optional[str] = None
    processingStatus: str
    errorMessage: Optional[str] = None
    fileSize: int
    chunkCount: int
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True

class DocumentDetailResponse(DocumentResponse):
    chunks: List[DocumentChunkResponse] = []

class DocumentUpdateRequest(BaseModel):
    category: Optional[str] = None
    department: Optional[str] = None
    version: Optional[str] = None

class DocumentStatsResponse(BaseModel):
    totalDocuments: int
    processedDocuments: int
    processingDocuments: int
    failedDocuments: int
    totalChunks: int
    categoryCounts: Dict[str, int]
    departmentCounts: Dict[str, int]
