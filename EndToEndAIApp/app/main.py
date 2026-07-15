from pathlib import Path
from html import escape
from typing import List

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from .models import ChatRequest, ChatResponse
from .services.llm import generate_answer
from .services.retrieval import get_context, load_knowledge_base

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="AI Chatbot",
    description="A beginner-friendly chatbot with API, UI, and simple retrieval.",
)

app.mount("/static", StaticFiles(directory=str(Path(__file__).resolve().parent / "static")), name="static")

knowledge_base = load_knowledge_base(BASE_DIR / "data" / "knowledge_base")
conversation_log: List[dict] = []


@app.get("/", response_class=HTMLResponse)
async def home(message: str = "", style: str = "simple"):
    answer_text = "Your answer will appear here."
    if message.strip():
        context = get_context(message, knowledge_base)
        answer_text = generate_answer(message, context, style)
        conversation_log.append(
            {
                "message": message,
                "answer": answer_text,
                "style": style,
            }
        )

    template_path = Path(__file__).resolve().parent / "templates" / "index.html"
    html = template_path.read_text(encoding="utf-8")
    html = html.replace("{{ message_value }}", escape(message))
    html = html.replace("{{ answer_text }}", escape(answer_text))
    return HTMLResponse(html)


@app.get("/api/health")
async def health():
    return {"status": "ok", "knowledge_documents": len(knowledge_base)}


@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        context = get_context(request.message, knowledge_base)
        answer = generate_answer(request.message, context, request.style)

        conversation_log.append(
            {
                "message": request.message,
                "answer": answer,
                "style": request.style,
            }
        )

        payload = ChatResponse(
            answer=answer,
            context=context,
            sources=[item["title"] for item in context],
            conversation_turns=len(conversation_log),
        )
        return payload.model_dump()
    except Exception as error:
        return {
            "answer": f"Error: {error}",
            "context": [],
            "sources": [],
            "conversation_turns": len(conversation_log),
        }
