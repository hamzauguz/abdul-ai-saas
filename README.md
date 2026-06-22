# Abdul AI SaaS

MVP AI SaaS app by **Abdul** — FastAPI backend + Next.js frontend + [Groq](https://console.groq.com/keys).

## Stack

- **Backend:** FastAPI + Groq API
- **Frontend:** Next.js + Tailwind CSS

## Quick start

### 1. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add your Groq API key to .env
uvicorn main:app --reload
```

API runs at `http://localhost:8000`

### 2. Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

App runs at `http://localhost:3000`

## Branches

| Branch | Feature |
|--------|---------|
| `feature/backend` | FastAPI + Groq chat endpoint |
| `feature/frontend` | Next.js chat UI |

## API

`POST /api/chat`

```json
{ "message": "Hello Abdul AI" }
```

Response:

```json
{ "reply": "...", "model": "llama-3.3-70b-versatile" }
```
