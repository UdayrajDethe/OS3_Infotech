from fastapi import APIRouter
from app.chatbot import get_response
from app.models import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    answer = get_response(request.question)
    return ChatResponse(answer=answer)