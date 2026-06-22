import os
from typing import Optional

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_MODEL = "llama-3.3-70b-versatile"
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

app = FastAPI(title="Abdul AI API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[url.strip() for url in FRONTEND_URL.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)
    model: Optional[str] = DEFAULT_MODEL


class ChatResponse(BaseModel):
    reply: str
    model: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not GROQ_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is not configured on the server.",
        )

    payload = {
        "model": request.model or DEFAULT_MODEL,
        "messages": [{"role": "user", "content": request.message}],
        "temperature": 0.7,
    }

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(GROQ_API_URL, json=payload, headers=headers)
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Could not reach Groq API.")

    if response.status_code != 200:
        try:
            error_body = response.json()
            detail = error_body.get("error", {}).get("message", response.text)
        except Exception:
            detail = response.text or "Groq API returned an error."
        raise HTTPException(status_code=response.status_code, detail=detail)

    data = response.json()
    try:
        reply = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise HTTPException(status_code=502, detail="Unexpected response from Groq API.")

    return ChatResponse(reply=reply, model=request.model or DEFAULT_MODEL)
