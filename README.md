# 🎓 RAG-Based College Information Assistant (CampusIQ)

A full-stack, enterprise-grade AI information assistant for colleges and universities powered by a genuine **Retrieval-Augmented Generation (RAG)** pipeline.

Students can ask college-related questions in natural language and receive grounded, accurate answers backed by verifiable source citations (document name, page number, relevance score). The system includes anti-hallucination guardrails, complete chat history, thumbs up/down feedback, and an administrative console for uploading, re-indexing, and managing college policies.

---

## 🏛️ System Architecture

```
STUDENT / USER                        COLLEGE ADMIN
      │                                     │
      ▼                                     ▼
┌──────────────┐                   ┌─────────────────┐
│ Ask Question │                   │ Admin Dashboard │
└──────┬───────┘                   └────────┬────────┘
       │                                    │
       ▼                               Upload (PDF/DOCX/TXT)
┌──────────────┐                            │
│Query Embedder│                            ▼
└──────┬───────┘                   ┌─────────────────┐
       │                           │ Text Extraction │
       ▼                           └────────┬────────┘
┌──────────────┐                            ▼
│Vector Search │◄──────────────────── Chunking & Cleaning
│  (ChromaDB)  │                            │
└──────┬───────┘                            ▼
       │                           ┌─────────────────┐
       ▼                           │   Embeddings    │
┌──────────────┐                   └────────┬────────┘
│Relevant Chunks│                           │
└──────┬───────┘                            ▼
       │                           ┌─────────────────┐
       ▼                           │ ChromaDB Index  │
┌──────────────┐                   └─────────────────┘
│Context Prompt│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│     LLM      │  (OpenAI / Groq / Gemini / Ollama / Local Fallback)
└──────┬───────┘
       │
       ▼
┌──────────────┐
│Grounded Answer│
└──────┬───────┘
       ├──► 📄 Source Citations (Document Name, Page #, Match Score)
       ├──► 💬 Chat History Persistence
       └──► 👍 Feedback Collection
```

---

## 🚀 Tech Stack

- **Frontend**:
  - React.js (Vite)
  - Tailwind CSS & Glassmorphism Design System
  - Zustand (State Management)
  - Axios (HTTP Client with JWT interceptors)
  - React Router DOM
  - Lucide React (Icons)
- **Backend**:
  - Python 3.10+
  - FastAPI (REST API framework)
  - SQLAlchemy (ORM)
  - SQLite (Zero-config local default) / PostgreSQL (Production ready)
  - JWT Authentication & Bcrypt Password Hashing
  - Pydantic v2 (Validation & Schemas)
- **RAG & Vector Storage**:
  - ChromaDB (Persistent Vector Store)
  - Sentence Transformers (`all-MiniLM-L6-v2`)
  - PyPDF & Python-Docx (Document parsing)
  - Multi-provider LLM support (OpenAI, Groq, Gemini, Ollama, Extractive Fallback)

---

## 📋 Prerequisites

Ensure you have the following installed on your system:
1. **Python 3.10 or higher** (`python --version`)
2. **Node.js 18 or higher** (`node --version`)
3. **npm** (`npm --version`)

---

## 🛠️ Step-by-Step Local Setup Guide

### Step 1: Clone or Navigate to the Project

```bash
cd Ragproject_folder
```

---

### Step 2: Backend Setup (FastAPI + ChromaDB)

1. Open a terminal and navigate to the `server/` directory:
   ```bash
   cd server
   ```

2. *(Recommended)* Create and activate a Python virtual environment:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. Install required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Verify your environment file:
   - A `.env` file is pre-configured in `server/`.
   - The system works out-of-the-box using SQLite and local semantic embeddings without needing any API keys.
   - *(Optional)* If you want to use cloud LLMs like OpenAI, Groq, or Gemini, add your API keys to `server/.env`:
     ```env
     # Optional: OpenAI
     LLM_PROVIDER=openai
     OPENAI_API_KEY=sk-your-openai-api-key

     # Optional: Groq
     LLM_PROVIDER=groq
     GROQ_API_KEY=gsk-your-groq-api-key
     ```

5. Seed sample college documents and user accounts:
   ```bash
   python seed_data.py
   ```
   *This automatically creates demo Admin and Student accounts and indexes sample college documents into ChromaDB (Hostel Rules, Undergraduate Admissions, Examination Policies, Scholarships, and Campus Placement Guidelines).*

6. Start the FastAPI backend server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
   The backend API will be running at: **http://localhost:8000**
   - API Docs (Swagger): **http://localhost:8000/docs**
   - Health Check: **http://localhost:8000/api/health**

---

### Step 3: Frontend Setup (React + Vite)

1. Open a **new separate terminal** and navigate to the `client/` directory:
   ```bash
   cd client
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the Vite development server:
   ```bash
   npm run dev
   ```

4. Open your browser and navigate to: **http://localhost:5173**

---

## 🔑 Demo Login Credentials

The seeding script generates standard test accounts:

| Role | Email | Password | Permissions |
| :--- | :--- | :--- | :--- |
| **🎓 Student** | `student@college.edu` | `Student@12345` | Ask questions, view sources, chat history, submit feedback |
| **🛡️ Admin** | `admin@college.edu` | `Admin@12345` | Upload documents, re-index ChromaDB, delete/edit policies, system metrics |

> **Tip**: The login page includes quick **1-Click Demo Buttons** for instant login!

---

## 💡 Sample Test Inquiries & RAG Verification

Test these queries to verify semantic retrieval and grounded answers:

1. **Hostel & Curfew**:
   > *"What is the annual hostel fee and what time do the gates close?"*
   - **Expected**: Rs 45,000 (Non-AC Double) / Rs 65,000 (AC Single), mess fee Rs 38,000, curfew at 9:30 PM weekdays.
   - **Source**: `Hostel Rules and Fee Structure 2026` (Page 1)

2. **Admissions**:
   > *"What are the eligibility criteria and application deadline for B.Tech?"*
   - **Expected**: 60% aggregate in 10+2 with Physics and Mathematics. Deadline June 20, 2026.
   - **Source**: `Undergraduate Admission Guidelines 2026` (Page 1)

3. **Examinations & Attendance**:
   > *"What is the minimum attendance required to sit for semester exams?"*
   - **Expected**: 75% mandatory attendance. Below 65% results in debarment.
   - **Source**: `Academic Calendar and Examination Regulations 2026` (Page 1)

4. **Anti-Hallucination / Unknown Question Test**:
   > *"What is the recipe for baking a chocolate cake?"*
   - **Expected**: `I couldn't find this information in the college knowledge base.` (Zero hallucinations!)

---

## 📡 REST API Reference

All routes are prefixed with `/api`.

### Health & Auth
- `GET  /api/health` — Service health check & LLM provider status
- `POST /api/auth/register` — Register a new student/admin account
- `POST /api/auth/login` — Login and receive JWT access token
- `GET  /api/auth/me` — Fetch current user profile
- `PUT  /api/auth/profile` — Update name, email, or password

### Documents & Knowledge Base
- `GET    /api/documents` — List uploaded documents (with search & filters)
- `GET    /api/documents/:id` — Get document details & chunk inspection
- `POST   /api/documents/upload` — Upload PDF/DOCX/TXT & trigger RAG ingestion *(Admin)*
- `PUT    /api/documents/:id` — Update document metadata *(Admin)*
- `DELETE /api/documents/:id` — Delete document & ChromaDB vectors *(Admin)*
- `POST   /api/documents/:id/reprocess` — Re-chunk & re-index document *(Admin)*

### Chat & Q&A
- `POST   /api/chat` — Submit query, retrieve context & generate answer
- `GET    /api/chat/conversations` — Get user conversation history
- `GET    /api/chat/conversations/:id` — Get conversation messages with sources
- `DELETE /api/chat/conversations/:id` — Delete conversation history

### Feedback & Admin
- `POST /api/feedback` — Submit thumbs up/down rating + comment
- `GET  /api/admin/dashboard` — High-level statistics (docs, chunks, users, chats)
- `GET  /api/admin/documents` — Administrative document table

---

## 📂 Project Directory Structure

```
Ragproject_folder/
├── README.md                      # Complete local running guide
├── ragspec.md                     # Single source of truth project specification
├── server/
│   ├── app/
│   │   ├── main.py                # FastAPI app entrypoint & routes assembly
│   │   ├── config/                # Settings & database configuration
│   │   ├── routes/                # Auth, Chat, Documents, Feedback, Admin routes
│   │   ├── controllers/           # Request handlers & logic dispatch
│   │   ├── services/              # Business logic (Auth, Document, Chat, Feedback)
│   │   ├── rag/                   # Core RAG pipeline
│   │   │   ├── document_loader.py # PDF/DOCX/TXT page extraction
│   │   │   ├── text_chunker.py    # Text cleaning, overlap & chunking
│   │   │   ├── embedding_service.py # Vector embedding generator
│   │   │   ├── vector_store.py    # ChromaDB collection management
│   │   │   ├── retriever.py       # Semantic search & score filtering
│   │   │   ├── prompt_builder.py  # Anti-hallucination prompt formatting
│   │   │   ├── llm_service.py     # Multi-LLM provider & fallback synthesizer
│   │   │   └── rag_pipeline.py    # Ingestion & Question-Answering orchestrator
│   │   ├── models/                # SQLAlchemy database models
│   │   └── schemas/               # Pydantic request/response schemas
│   ├── uploads/                   # Uploaded document files
│   ├── chroma_db/                 # Persistent ChromaDB vector storage
│   ├── seed_data.py               # Seed script with default users & documents
│   ├── requirements.txt           # Python dependencies
│   └── .env                       # Environment configuration
└── client/
    ├── index.html                 # Main HTML template
    ├── package.json               # Frontend dependencies & scripts
    ├── vite.config.js             # Vite configuration with API proxy
    ├── tailwind.config.js         # Tailwind CSS styling config
    └── src/
        ├── index.css              # Custom styles & glassmorphism
        ├── App.jsx                # Router & protected route setup
        ├── main.jsx               # React DOM entrypoint
        ├── components/            # UI components (AppShell, ChatWindow, SourceCard, etc.)
        ├── pages/                 # Pages (Landing, Login, Register, Dashboard, Chat, Admin, Settings)
        ├── store/                 # Zustand state stores (authStore, chatStore)
        └── services/              # Axios API service
```

---

## 🔒 Security & Grounding Features

1. **Role-Based Access Control**: Admin endpoints are strictly protected by JWT tokens checking `role === 'admin'`.
2. **Context Isolation**: Document contents are treated strictly as data, never executed as instructions.
3. **Anti-Hallucination Verification**: Chunks below the similarity threshold (default `0.30`) are ignored, triggering explicit refusal messages for out-of-scope queries.
4. **Secret Protection**: API keys and database credentials reside only in backend environment variables and are never transmitted to the frontend.
