import os
import sys
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app

def test_api():
    client = TestClient(app)

    print("==================================================")
    print("      TESTING ALL REST API ENDPOINTS             ")
    print("==================================================")

    # 1. Health Check
    res = client.get("/api/health")
    assert res.status_code == 200, f"Health check failed: {res.text}"
    print("  [PASS] GET /api/health:", res.json()["status"])

    # 2. Student Login
    res = client.post("/api/auth/login", json={
        "email": "student@college.edu",
        "password": "Student@12345"
    })
    assert res.status_code == 200, f"Student login failed: {res.text}"
    student_token = res.json()["access_token"]
    student_headers = {"Authorization": f"Bearer {student_token}"}
    print("  [PASS] POST /api/auth/login (Student)")

    # 3. Admin Login
    res = client.post("/api/auth/login", json={
        "email": "admin@college.edu",
        "password": "Admin@12345"
    })
    assert res.status_code == 200, f"Admin login failed: {res.text}"
    admin_token = res.json()["access_token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}
    print("  [PASS] POST /api/auth/login (Admin)")

    # 4. Auth Me
    res = client.get("/api/auth/me", headers=student_headers)
    assert res.status_code == 200
    assert res.json()["email"] == "student@college.edu"
    print("  [PASS] GET /api/auth/me")

    # 5. List Documents
    res = client.get("/api/documents", headers=student_headers)
    assert res.status_code == 200
    docs = res.json()
    assert len(docs) >= 5
    print(f"  [PASS] GET /api/documents ({len(docs)} documents returned)")

    # 6. Chat Endpoint
    res = client.post("/api/chat", headers=student_headers, json={
        "question": "What is the hostel fee for double occupancy?"
    })
    assert res.status_code == 200
    chat_res = res.json()
    assert chat_res["grounded"] is True
    assert len(chat_res["sources"]) > 0
    msg_id = chat_res["messageId"]
    conv_id = chat_res["conversationId"]
    print(f"  [PASS] POST /api/chat (Answer generated with {len(chat_res['sources'])} sources)")

    # 7. Get Conversation Detail
    res = client.get(f"/api/chat/conversations/{conv_id}", headers=student_headers)
    assert res.status_code == 200
    assert len(res.json()["messages"]) >= 1
    print("  [PASS] GET /api/chat/conversations/:id")

    # 8. Submit Feedback
    res = client.post("/api/feedback", headers=student_headers, json={
        "messageId": msg_id,
        "rating": "helpful",
        "comment": "Very precise information, thank you!"
    })
    assert res.status_code == 200
    assert res.json()["rating"] == "helpful"
    print("  [PASS] POST /api/feedback")

    # 9. Admin Dashboard Metrics
    res = client.get("/api/admin/dashboard", headers=admin_headers)
    assert res.status_code == 200
    stats = res.json()
    assert stats["totalDocuments"] >= 5
    print(f"  [PASS] GET /api/admin/dashboard (Total Chunks: {stats['totalChunks']}, Users: {stats['totalUsers']})")

    # 10. Admin Documents List
    res = client.get("/api/admin/documents", headers=admin_headers)
    assert res.status_code == 200
    print(f"  [PASS] GET /api/admin/documents ({len(res.json())} admin docs)")

    print("==================================================")
    print("      ALL REST API ENDPOINTS PASSED!             ")
    print("==================================================")

if __name__ == "__main__":
    test_api()
