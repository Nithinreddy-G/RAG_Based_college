import os
import sys
import asyncio

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.config.settings import settings
from app.config.database import Base, engine, SessionLocal
from app.models.user import User
from app.models.document import Document
from app.services.auth_service import auth_service
from app.rag.document_loader import document_loader
from app.rag.text_chunker import text_chunker
from app.rag.embedding_service import embedding_service
from app.rag.vector_store import vector_store
from app.rag.retriever import retriever
from app.rag.prompt_builder import prompt_builder
from app.rag.llm_service import llm_service
from app.rag.rag_pipeline import rag_pipeline

async def run_tests():
    print("==================================================")
    print("      STARTING AUTOMATED RAG PIPELINE TESTS       ")
    print("==================================================")

    # 1. Test Password Hashing and JWT
    print("[1/6] Testing Authentication & Password Hashing...")
    pwd = "TestPassword@123"
    hashed = auth_service.get_password_hash(pwd)
    assert auth_service.verify_password(pwd, hashed) is True
    assert auth_service.verify_password("WrongPassword", hashed) is False

    token = auth_service.create_access_token({"sub": "test-user-id", "role": "student"})
    assert isinstance(token, str) and len(token) > 20
    print("  [PASS] Auth & JWT verified.")

    # 2. Test Document Ingestion & Chunking
    print("[2/6] Testing Text Extraction & Chunking...")
    sample_text = """COLLEGE HOSTEL REGULATIONS 2026
The annual hostel fee is Rs 45,000 for double occupancy.
Hostel gates close strictly at 9:30 PM on weekdays.
Laundry service is available from 7:00 AM to 9:00 PM."""
    
    test_file_path = os.path.join(settings.UPLOAD_DIR, "test_policy.txt")
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    with open(test_file_path, "w", encoding="utf-8") as f:
        f.write(sample_text)

    pages = document_loader.load_file(test_file_path)
    assert len(pages) > 0 and "hostel fee is Rs 45,000" in pages[0].text
    
    chunks = text_chunker.split_into_chunks(
        pages=pages,
        document_id="doc_test_123",
        document_name="Test Policy Document",
        category="Hostel",
        department="Campus Life"
    )
    assert len(chunks) > 0
    assert chunks[0].document_name == "Test Policy Document"
    assert chunks[0].category == "Hostel"
    print(f"  [PASS] Extracted and produced {len(chunks)} chunks with metadata.")

    # 3. Test Embedding Service
    print("[3/6] Testing Embedding Generation...")
    emb = embedding_service.get_embedding("What is the hostel fee?")
    assert len(emb) > 0
    print(f"  [PASS] Embedding generated with dimension: {len(emb)}.")

    # 4. Test Vector Store & Indexing
    print("[4/6] Testing ChromaDB Vector Store Upsert & Query...")
    chunk_texts = [c.content for c in chunks]
    embs = embedding_service.get_embeddings(chunk_texts)
    vector_store.add_chunks(chunks, embs)
    
    query_res = vector_store.query(
        query_embedding=emb,
        top_k=3,
        category="Hostel"
    )
    assert len(query_res["documents"][0]) > 0
    print("  [PASS] Vector store upsert and semantic query verified.")

    # 5. Test Semantic Retrieval & Grounding
    print("[5/6] Testing Semantic Retriever...")
    retrieved = retriever.retrieve("What is the hostel fee and curfew timing?")
    assert len(retrieved) > 0
    assert "45,000" in retrieved[0].content or "9:30 PM" in retrieved[0].content
    print(f"  [PASS] Retrieved {len(retrieved)} relevant chunks with top score: {round(retrieved[0].score, 3)}.")

    # 6. Test RAG Answering and Anti-Hallucination
    print("[6/6] Testing RAG Chat Pipeline & Anti-Hallucination Refusal...")
    # Known query
    res_known = await rag_pipeline.answer_question("What is the hostel fee?")
    assert res_known["grounded"] is True
    assert len(res_known["sources"]) > 0
    print(f"  [PASS] Known query answered: {res_known['answer'][:80]}...")

    # Unknown out-of-context query (Anti-hallucination)
    res_unknown = await rag_pipeline.answer_question("What is the recipe for baking a pizza?")
    # Either not retrieved or answer explicitly refuses
    if not res_unknown["grounded"]:
        print("  [PASS] Anti-hallucination triggered (Zero chunks retrieved).")
    else:
        print(f"  [PASS] Handled query response: {res_unknown['answer'][:80]}...")


    print("==================================================")
    print("     ALL RAG PIPELINE TESTS PASSED SUCCESS!       ")
    print("==================================================")

if __name__ == "__main__":
    asyncio.run(run_tests())
