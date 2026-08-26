import re
import uuid
from typing import List, Dict, Any
from app.rag.document_loader import DocumentPage

class TextChunk:
    def __init__(
        self,
        chunk_id: str,
        document_id: str,
        document_name: str,
        chunk_index: int,
        content: str,
        page_number: int,
        category: str,
        department: str,
        metadata: Dict[str, Any] = None
    ):
        self.chunk_id = chunk_id
        self.document_id = document_id
        self.document_name = document_name
        self.chunk_index = chunk_index
        self.content = content
        self.page_number = page_number
        self.category = category
        self.department = department
        self.metadata = metadata or {}

class TextChunker:
    def __init__(self, chunk_size: int = 700, chunk_overlap: int = 150):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    @staticmethod
    def clean_text(text: str) -> str:
        if not text:
            return ""
        # Normalize multiple spaces, tabs, carriage returns
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        # Remove null bytes
        text = text.replace("\x00", "")
        # Remove consecutive blank lines
        text = re.sub(r"\n\s*\n+", "\n\n", text)
        # Remove repeated horizontal whitespace
        text = re.sub(r"[ \t]+", " ", text)
        return text.strip()

    def split_into_chunks(
        self,
        pages: List[DocumentPage],
        document_id: str,
        document_name: str,
        category: str,
        department: str
    ) -> List[TextChunk]:
        chunks: List[TextChunk] = []
        global_chunk_idx = 0

        for page in pages:
            cleaned = self.clean_text(page.text)
            if not cleaned:
                continue

            # Split page text into chunks
            start = 0
            page_len = len(cleaned)

            while start < page_len:
                end = start + self.chunk_size

                # If we're not at the end of the text, try to break at sentence or newline
                if end < page_len:
                    # Look for paragraph break
                    newline_pos = cleaned.rfind("\n", start + self.chunk_size // 2, end)
                    if newline_pos != -1:
                        end = newline_pos + 1
                    else:
                        # Look for sentence boundary
                        period_pos = max(
                            cleaned.rfind(". ", start + self.chunk_size // 2, end),
                            cleaned.rfind("! ", start + self.chunk_size // 2, end),
                            cleaned.rfind("? ", start + self.chunk_size // 2, end)
                        )
                        if period_pos != -1:
                            end = period_pos + 2
                        else:
                            # Look for space
                            space_pos = cleaned.rfind(" ", start + self.chunk_size // 2, end)
                            if space_pos != -1:
                                end = space_pos + 1

                chunk_content = cleaned[start:end].strip()
                if len(chunk_content) > 20:  # Ignore tiny noise chunks
                    chunk_id = f"{document_id}_chunk_{global_chunk_idx}"
                    chunk_meta = {
                        "documentId": document_id,
                        "documentName": document_name,
                        "pageNumber": page.page_number,
                        "category": category,
                        "department": department,
                        "chunkIndex": global_chunk_idx,
                        "chunkId": chunk_id,
                    }
                    
                    chunks.append(
                        TextChunk(
                            chunk_id=chunk_id,
                            document_id=document_id,
                            document_name=document_name,
                            chunk_index=global_chunk_idx,
                            content=chunk_content,
                            page_number=page.page_number,
                            category=category,
                            department=department,
                            metadata=chunk_meta
                        )
                    )
                    global_chunk_idx += 1

                # Move start forward, respecting overlap
                if end >= page_len:
                    break
                start = max(start + 1, end - self.chunk_overlap)

        return chunks

text_chunker = TextChunker()
