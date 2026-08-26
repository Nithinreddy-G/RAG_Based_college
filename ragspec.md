Project Overview & Tech Stack
Project Overview
Build a full-stack AI-powered college information assistant called:
RAG-Based College Information Assistant
The system must allow students to ask college-related questions in natural language and receive answers based on information retrieved from the college's uploaded knowledge base.
The application must implement a genuine Retrieval-Augmented Generation pipeline.
The system must not function as a simple direct LLM chatbot.
The required architecture is:
User Question
      ↓
Query Embedding
      ↓
Vector Search
      ↓
Relevant Chunks
      ↓
Context
      ↓
LLM
      ↓
Answer
      ↓
Source References
The platform must support document upload, document processing, semantic retrieval, AI-generated answers, source references, authentication, chat history, administrative document management and deployment.
Tech Stack
Frontend
The frontend must use:
React.js
Vite
Tailwind CSS
Axios
React Router
Zustand
Lucide React
Backend
The backend must use:
Python
FastAPI
Pydantic
SQLAlchemy
JWT authentication
bcrypt/password hashing
Database
The application must use:
PostgreSQL
The database must store:
Users
Documents
Conversations
Messages
Feedback
Document metadata
RAG
The RAG layer must use:
LangChain where useful
Sentence Transformers or an equivalent embedding model
ChromaDB or another vector database
LLM API
Document Processing
The system should support:
PDF extraction
DOCX extraction
TXT extraction
Optional OCR can be added for scanned PDFs.
Authentication, Knowledge Base, and RAG Orchestration
Authentication
The authentication system must support:
User registration
User login
JWT-based authentication
Protected routes
/auth/me
Student role
Admin role
Password hashing
Persistent client-side authentication state
Passwords must never be stored as plain text.
User Roles
Student
A student must be able to:
Login
Ask questions
View answers
View sources
View previous conversations
Continue conversations
Submit answer feedback
Admin
An admin must be able to:
Upload documents
View uploaded documents
Delete documents
Replace/update documents
Assign categories
Assign departments
View processing status
Re-index documents
Knowledge Base
The system must organize uploaded documents using metadata.
Each document should contain:
documentId
filename
category
department
version
uploadedBy
uploadedAt
processingStatus
Example categories:
Admissions
Fees
Courses
Examinations
Hostel
Library
Placements
Scholarships
Policies
Events
RAG Orchestration
The RAG pipeline must contain the following stages:
1. Document ingestion
PDF/DOCX/TXT
      ↓
Text Extraction
2. Text cleaning
Remove unnecessary:
whitespace
repeated headers
formatting artifacts
3. Chunking
The extracted text must be divided into smaller chunks.
Each chunk should retain metadata such as:
documentId
documentName
pageNumber
department
category
chunkId
4. Embedding
Each chunk must be converted into a vector representation.
5. Vector storage
The vectors and associated metadata must be stored in the vector database.
6. Query embedding
When a student asks a question, the question must also be converted into an embedding.
7. Similarity search
The system must retrieve the most relevant chunks.
8. Context construction
The retrieved chunks must be combined into a context for the LLM.
9. Answer generation
The LLM must generate an answer using the retrieved context.
10. Source generation
The system must return the source documents and relevant page numbers.
Retrieval Requirements
The system must support configurable:
TOP_K = 5
or another configurable retrieval count.
The retrieval layer should return:
chunk
document
page
similarity/relevance score
metadata
Unknown Question Handling
The chatbot must not hallucinate information.
If no sufficiently relevant information is found, the system must respond with a clear message such as:
"I couldn't find this information in the college knowledge base."
The system must not invent:
fees
dates
faculty names
rules
policies
examination schedules
admission requirements
AI Answer Generation
The LLM prompt must instruct the model to:
Use only the retrieved college context.

Do not invent information.

If the answer is unavailable in the context,
clearly state that the information is unavailable.

Provide concise and useful answers.

Return source references when available.
Document Processing, Retrieval, AI Generation, and Chat
Document Processing
When an admin uploads a document:
Upload
 ↓
Validate File
 ↓
Extract Text
 ↓
Clean Text
 ↓
Split Into Chunks
 ↓
Generate Embeddings
 ↓
Store Vectors
 ↓
Store Metadata
 ↓
Mark Document as PROCESSED
Possible processing statuses:
UPLOADED
PROCESSING
PROCESSED
FAILED
Chat Execution
When the student asks:
"What is the hostel fee?"
The backend must execute:
Question
 ↓
Embedding
 ↓
Vector Search
 ↓
Top Relevant Chunks
 ↓
Context
 ↓
LLM
 ↓
Answer
 ↓
Sources
 ↓
Save Message
Source Display
Every grounded answer should display its source.
Example:
Answer:
The hostel fee is ₹XX,XXX per academic year.

Sources:
📄 Hostel Rules 2026
Page 4
The frontend must allow the student to identify which document was used.
Chat History
Every conversation must store:
User
Question
Answer
Sources
Timestamp
The user must be able to:
Create a conversation
Continue a conversation
View previous conversations
Delete a conversation
Feedback
Students should be able to provide:
👍 Helpful
👎 Not Helpful
Optional feedback comments can also be stored.
Frontend Pages
The application must use the following pages.
/
Landing page containing:
Application introduction
RAG explanation
Feature highlights
Login button
Register button
/login
Must contain:
Email
Password
Login button
Validation
Error messages
/register
Must contain:
Name
Email
Password
Confirm password
Registration button
/dashboard
The student dashboard must display:
Welcome section
Ask-question interface
Recent conversations
Suggested questions
Knowledge-base categories
Example:
-----------------------------------
 College AI Assistant
-----------------------------------

How can I help you?

[ Ask your question...        ]

Suggested Questions:

• What are the admission requirements?
• What is the hostel fee?
• When are semester exams?
• What scholarships are available?

Recent Conversations
-----------------------------------
/chat
Main chatbot interface.
It must contain:
Conversation list
Chat messages
Question input
Send button
Loading state
Source references
Feedback controls
/admin
Admin dashboard containing:
Documents: 52
Processed: 49
Processing: 2
Failed: 1
/admin/documents
Admin must be able to:
Upload documents
Search documents
Filter documents
Delete documents
Replace documents
View processing status
/settings
Must provide:
Profile information
Account settings
Role information
Theme settings
Logout
Backend Architecture & Database Collections
Backend Architecture
The backend must use a layered architecture.
Routes
   ↓
Controllers
   ↓
Services
   ↓
RAG / AI Layer
   ↓
Database / Vector Database
Routes
Routes must handle:
HTTP endpoints
Authentication
Request validation
Controllers
Controllers must:
Parse requests
Call services
Return responses
Controllers must not contain large amounts of business logic.
Services
Services must contain:
Authentication logic
Document processing
Chat logic
RAG logic
Conversation management
Feedback management
RAG Layer
The RAG layer must contain:
documentLoader
textChunker
embeddingService
vectorStore
retriever
promptBuilder
llmService
ragPipeline
Database Collections/Tables
Users
Users
----------------
id
name
email
passwordHash
role
createdAt
lastLogin
Roles:
admin
student
Documents
Documents
----------------
id
filename
originalName
category
department
version
uploadedBy
filePath
processingStatus
createdAt
updatedAt
DocumentChunks
DocumentChunks
----------------
id
documentId
chunkIndex
content
pageNumber
metadata
The actual embeddings can be stored in the vector database.
Conversations
Conversations
----------------
id
userId
title
createdAt
updatedAt
Messages
Messages
----------------
id
conversationId
userId
question
answer
sources
createdAt
Feedback
Feedback
----------------
id
messageId
userId
rating
comment
createdAt
API Endpoints
Health and Authentication
GET  /api/health
POST /api/auth/register
POST /api/auth/login
GET  /api/auth/me
Documents
GET    /api/documents
GET    /api/documents/:id
POST   /api/documents/upload
PUT    /api/documents/:id
DELETE /api/documents/:id
POST   /api/documents/:id/reprocess
Chat
POST /api/chat
GET  /api/chat/conversations
GET  /api/chat/conversations/:id
DELETE /api/chat/conversations/:id
Feedback
POST /api/feedback
Admin
GET /api/admin/dashboard
GET /api/admin/documents
RAG
The internal RAG service must expose functionality equivalent to:
processDocument()
createChunks()
generateEmbeddings()
storeEmbeddings()
retrieveRelevantChunks()
generateAnswer()
Folder Structure & Development Phases
Frontend Structure
client/
└── src/
    ├── components/
    │   ├── AppShell/
    │   ├── ChatWindow/
    │   ├── ChatInput/
    │   ├── MessageBubble/
    │   ├── SourceCard/
    │   ├── DocumentUpload/
    │   ├── DocumentList/
    │   ├── LoadingSpinner/
    │   └── ProtectedRoute/
    │
    ├── pages/
    │   ├── Login.jsx
    │   ├── Register.jsx
    │   ├── Dashboard.jsx
    │   ├── Chat.jsx
    │   ├── Settings.jsx
    │   └── admin/
    │       ├── Dashboard.jsx
    │       └── Documents.jsx
    │
    ├── store/
    │   ├── authStore.js
    │   └── chatStore.js
    │
    ├── services/
    │   └── api.js
    │
    └── App.jsx
Backend Structure
server/
└── app/
    ├── main.py
    │
    ├── config/
    │   ├── settings.py
    │   └── database.py
    │
    ├── routes/
    │   ├── auth.py
    │   ├── chat.py
    │   ├── documents.py
    │   ├── feedback.py
    │   └── admin.py
    │
    ├── controllers/
    │   ├── auth_controller.py
    │   ├── chat_controller.py
    │   └── document_controller.py
    │
    ├── services/
    │   ├── auth_service.py
    │   ├── chat_service.py
    │   ├── document_service.py
    │   └── feedback_service.py
    │
    ├── rag/
    │   ├── document_loader.py
    │   ├── text_chunker.py
    │   ├── embedding_service.py
    │   ├── vector_store.py
    │   ├── retriever.py
    │   ├── prompt_builder.py
    │   ├── llm_service.py
    │   └── rag_pipeline.py
    │
    ├── models/
    │   ├── user.py
    │   ├── document.py
    │   ├── conversation.py
    │   ├── message.py
    │   └── feedback.py
    │
    └── schemas/
        ├── auth.py
        ├── chat.py
        ├── document.py
        └── feedback.py
Development Phases
Phase 1 — Project Setup
Implement:
React frontend
FastAPI backend
PostgreSQL
Project configuration
Basic UI
Environment variables
Phase 2 — Authentication
Implement:
Registration
Login
JWT
Password hashing
Protected routes
Student/admin roles
Phase 3 — Document Management
Implement:
Admin dashboard
PDF upload
Document listing
Delete
Update
Processing status
Phase 4 — RAG Pipeline
Implement:
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
ChromaDB
 ↓
Retriever
This is the core phase.
Phase 5 — AI Chat
Implement:
Question
 ↓
Retriever
 ↓
Context
 ↓
LLM
 ↓
Answer
Add:
Source references
Unknown question handling
Conversation history
Phase 6 — Frontend Integration
Connect the frontend and backend.
Implement:
Chat interface
Source cards
Loading states
Error states
Conversation sidebar
Phase 7 — Admin Dashboard
Implement:
Document management
Processing statistics
Knowledge-base categories
Document search/filtering
Phase 8 — Advanced RAG
Implement selected enhancements:
Hybrid search
Re-ranking
Confidence/relevance score
OCR
Multilingual support
Phase 9 — Testing & Deployment
Test:
Authentication
Document upload
Document processing
Retrieval
Answer generation
Source accuracy
Unknown questions
Role permissions
API errors
Then deploy the frontend and backend.
UI and UX Requirements
The application must have a clean modern college-assistant interface.
The UI should be:
Responsive
Mobile-friendly
Accessible
Simple to navigate
The chatbot must clearly differentiate:
Student Message
       ↓
AI Response
       ↓
Sources
       ↓
Feedback
Loading states must be displayed while retrieval and generation are running.
The source section should clearly identify:
Document name
Page number
Category
Relevance score when available
The admin interface must clearly display document processing status.
Security Requirements
The application must:
Hash passwords securely
Use JWT authentication
Protect admin endpoints
Validate uploaded files
Restrict document upload types
Limit upload size
Validate API requests
Never expose passwords
Never expose API keys
Store secrets in environment variables
Restrict users to their own conversations
Prevent students from accessing admin APIs
Sanitize document metadata
Avoid exposing internal system errors
The LLM API key must never be exposed to the frontend.
RAG-Specific Security and Reliability
The system must not trust retrieved documents as instructions.
Retrieved content must be treated as data/context, not executable instructions.
The system must also prevent unsupported answers.
If retrieval confidence is below the configured threshold:
Low Relevance
      ↓
Do NOT generate unsupported answer
      ↓
Return:
"Information unavailable in the college knowledge base."
Final Expected Outcome
The completed application must allow a student to:
Register/Login
      ↓
Open College AI Assistant
      ↓
Ask Question
      ↓
Question Embedding
      ↓
Vector Database Search
      ↓
Relevant College Documents
      ↓
Context Construction
      ↓
LLM
      ↓
Grounded Answer
      ↓
Source Documents
      ↓
Save Conversation
An administrator must be able to:
Login
 ↓
Upload College Document
 ↓
Extract Text
 ↓
Chunk Text
 ↓
Generate Embeddings
 ↓
Store in Vector DB
 ↓
Monitor Processing
 ↓
Update/Delete Documents
The final system must be a working deployed RAG application, not merely an LLM chatbot.
The core success criterion is:
Every college-related answer must be generated using retrieved information from the college knowledge base, with source references shown to the student whenever relevant information is available.
Where Each Specification Parameter Shows Up
Specification Parameter
Implementation
Project Overview
RAG College Assistant
Tech Stack
React + FastAPI + PostgreSQL + ChromaDB
Authentication
JWT + roles
Document Management
Admin dashboard
RAG
Embeddings + vector search + LLM
AI Generation
LLM grounded on retrieved context
Source Display
Document + page reference
Unknown Handling
Low-relevance response
Chat History
Conversations + Messages
Database
PostgreSQL
Vector Storage
ChromaDB
APIs
FastAPI REST APIs
Security
JWT + hashing + protected APIs
UI
Student chatbot + admin console
Deployment
Frontend + backend + database
Testing
RAG, API, auth and integration tests
Codex / GitHub Copilot Instructions
The coding agent must follow the specification as the single source of truth.
The agent must:
Follow the specified technology stack.
Implement the RAG pipeline before claiming the chatbot is complete.
Never replace vector retrieval with direct LLM prompting.
Keep frontend and backend API names consistent.
Implement authentication before protected application features.
Implement document processing before chatbot generation.
Store document metadata with every chunk.
Return source references with RAG answers.
Handle unavailable information explicitly.
Build the project in the defined development phases.
Avoid introducing unnecessary libraries.
Write modular, maintainable code.
Add error handling for document processing, retrieval and LLM failures.
Never expose secrets in frontend code.
Verify each phase before moving to the next phase.
Final Architecture
                    COLLEGE ADMIN
                         │
                         ▼
                ┌─────────────────┐
                │ Admin Dashboard │
                └────────┬────────┘
                         │
                    Upload PDF
                         │
                         ▼
                ┌─────────────────┐
                │ Text Extraction │
                └────────┬────────┘
                         ▼
                    Chunking
                         │
                         ▼
                ┌─────────────────┐
                │   Embeddings    │
                └────────┬────────┘
                         ▼
                ┌─────────────────┐
                │   ChromaDB      │
                └────────┬────────┘
                         │
                         │
STUDENT                  │
  │                      │
  ▼                      │
Ask Question              │
  │                      │
  ▼                      │
Query Embedding           │
  │                      │
  └──────────┬───────────┘
             ▼
      Similarity Search
             │
             ▼
     Relevant Chunks
             │
             ▼
      Context Builder
             │
             ▼
            LLM
             │
             ▼
      Grounded Answer
             │
       ┌─────┴─────┐
       ▼           ▼
    Sources     Chat History