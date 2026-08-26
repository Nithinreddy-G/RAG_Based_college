import os
from typing import List, Dict, Any
from pypdf import PdfReader
import docx

class DocumentPage:
    def __init__(self, page_number: int, text: str):
        self.page_number = page_number
        self.text = text

class DocumentLoader:
    @staticmethod
    def load_pdf(file_path: str) -> List[DocumentPage]:
        pages = []
        try:
            reader = PdfReader(file_path)
            for idx, page in enumerate(reader.pages):
                text = page.extract_text() or ""
                pages.append(DocumentPage(page_number=idx + 1, text=text))
        except Exception as e:
            raise ValueError(f"Error extracting PDF text from {file_path}: {str(e)}")
        return pages

    @staticmethod
    def load_docx(file_path: str) -> List[DocumentPage]:
        pages = []
        try:
            doc = docx.Document(file_path)
            paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
            full_text = "\n\n".join(paragraphs)
            
            # Approximate pages by word count ~ 400 words per page if no page breaks
            words = full_text.split()
            words_per_page = 400
            if not words:
                pages.append(DocumentPage(page_number=1, text=""))
            else:
                for i in range(0, len(words), words_per_page):
                    page_words = words[i:i + words_per_page]
                    page_num = (i // words_per_page) + 1
                    pages.append(DocumentPage(page_number=page_num, text=" ".join(page_words)))
        except Exception as e:
            raise ValueError(f"Error extracting DOCX text from {file_path}: {str(e)}")
        return pages

    @staticmethod
    def load_txt(file_path: str) -> List[DocumentPage]:
        pages = []
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            
            words = content.split()
            words_per_page = 400
            if not words:
                pages.append(DocumentPage(page_number=1, text=""))
            else:
                for i in range(0, len(words), words_per_page):
                    page_words = words[i:i + words_per_page]
                    page_num = (i // words_per_page) + 1
                    pages.append(DocumentPage(page_number=page_num, text=" ".join(page_words)))
        except Exception as e:
            raise ValueError(f"Error reading TXT file {file_path}: {str(e)}")
        return pages

    @classmethod
    def load_file(cls, file_path: str) -> List[DocumentPage]:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".pdf":
            return cls.load_pdf(file_path)
        elif ext == ".docx":
            return cls.load_docx(file_path)
        elif ext in [".txt", ".md"]:
            return cls.load_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}. Supported formats are .pdf, .docx, .txt")

document_loader = DocumentLoader()
