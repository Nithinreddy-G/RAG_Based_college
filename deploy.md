# Deploying CampusIQ

This guide deploys the FastAPI backend to Render and the Vite frontend to Vercel.

## 1. Prepare the repository

Create a Git repository and push the project to GitHub:

```powershell
cd c:\Users\user\OneDrive\Desktop\Ragproject_folder
git init
git add .
git status
git commit -m "Prepare project for deployment"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repository>.git
git push -u origin main
```

Before committing, confirm that `server/.env`, database files, ChromaDB data, `uploads/`, `client/node_modules/`, and `client/dist/` are not listed in `git status`. Never commit an API key or production secret.

## 2. Create a Render PostgreSQL database

1. Open [Render](https://render.com) and create a **PostgreSQL** database.
2. Choose a region close to the web service.
3. Copy the database's **Internal Database URL**. It will be used as `DATABASE_URL` on the backend.

The current application uses SQLAlchemy and accepts Render's PostgreSQL URL. Use the internal URL when the database and web service are in the same Render account/region.

## 3. Deploy the backend on Render

Create a **Web Service** from the GitHub repository with these settings:

| Setting | Value |
| --- | --- |
| Root Directory | `server` |
| Runtime | `Python 3` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| Health Check Path | `/api/health` |

Add these environment variables in Render. Use **Generate** for `SECRET_KEY` and do not reuse the local value.

```text
DATABASE_URL=<Render internal PostgreSQL URL>
SECRET_KEY=<long-random-production-secret>
LLM_PROVIDER=groq
GROQ_API_KEY=<your Groq key>
GROQ_MODEL=llama-3.3-70b-versatile
RETRIEVAL_TOP_K=5
SIMILARITY_THRESHOLD=0.30
CHROMA_COLLECTION_NAME=college_knowledge_base
MAX_UPLOAD_SIZE_MB=25
ALLOWED_EXTENSIONS=.pdf,.docx,.txt
```
http://localhost:5173/
Choose one LLM provider. For OpenAI, use `LLM_PROVIDER=openai`, `OPENAI_API_KEY`, and `OPENAI_MODEL` instead. The fallback provider can run without an API key but does not provide the same answer quality as a hosted LLM.

### Persistent RAG data

Render's normal web-service filesystem is temporary. Without persistent storage, uploaded documents and the ChromaDB index can disappear after a redeploy or restart.

For a single Render service, add a **Persistent Disk** and set:

```text
CHROMA_PERSIST_DIRECTORY=/var/data/chroma_db
UPLOAD_DIR=/var/data/uploads
```

Mount the disk at `/var/data`. The free Render web-service plan may not support persistent disks. For production, use a paid persistent disk or update the application to store uploads and vector data in managed external services.

After the backend deploys, copy its public URL, for example:

```text
https://campusiq-api.onrender.com
```

Verify it in a browser at `https://campusiq-api.onrender.com/api/health`.

## 4. Configure and deploy the frontend on Vercel

1. Open [Vercel](https://vercel.com), import the same GitHub repository, and select the `client` directory.
2. Set **Framework Preset** to `Vite`.
3. Set **Build Command** to `npm run build`.
4. Set **Output Directory** to `dist`.
5. Confirm `client/vercel.json` forwards `/api/*` requests to the deployed Render backend. The frontend calls `/api` on the same origin, avoiding browser CORS preflights. Update the rewrite destination if the Render service URL changes.

## 5. First production setup

1. Open the deployed Vercel URL.
2. Register a student account and test login, chat, conversation history, sources, and feedback.
3. Create the admin account using the backend's configured admin seed process, then change its password immediately.
4. Sign in as admin and upload the college PDFs, DOCX files, or TXT files through the admin documents page.
5. Wait for documents to reach `PROCESSED`, then ask a question whose answer is in an uploaded document.
6. Test an unrelated question and confirm the application returns its unavailable-information response instead of inventing an answer.

Do not rely on the local SQLite database, local `uploads/` directory, or local `chroma_db/` directory in production; these are intentionally ignored by Git. Re-index documents after a fresh production database or vector-store setup.

## 6. Troubleshooting

- **Frontend cannot reach the API:** confirm the `/api/:path*` rewrite in `client/vercel.json` points to the correct Render URL, then redeploy Vercel.
- **Intermittent question failures on Render:** free instances can spin down while idle. The frontend retries temporary 503 chat responses; use an always-on Render instance to avoid cold starts.
- **CORS errors:** Vercel forwards API requests server-side, so browser requests are same-origin. For direct calls to the Render API from another origin, configure that origin in the backend CORS settings.
- **Render health check fails:** inspect the Render logs and confirm the start command runs from the `server` root directory.
- **Answers disappear after restart:** configure the persistent disk paths above and re-index the documents.
- **Slow first request:** Sentence Transformers downloads and loads the embedding model during startup; allow the service time to finish warming up.
- **Database connection errors:** use Render's internal PostgreSQL URL, not the external URL, when both services run on Render.

## 7. Recommended production checks

- Replace the default seeded admin credentials and use a strong generated `SECRET_KEY`.
- Keep all API keys in Render environment variables and never in frontend variables.
- Add a custom domain and HTTPS after the initial deployment works.
- Review Render logs and test `/api/health` after every backend deployment.