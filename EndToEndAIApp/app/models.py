from typing import List, Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(default="", description="User question or prompt")
    style: Literal["simple", "detailed", "teacher"] = "simple"


class ChatResponse(BaseModel):
    answer: str
    context: List[dict]
    sources: List[str]
    conversation_turns: int


class TaskRequest(BaseModel):
    project_title: str = Field(..., min_length=1)
    summary: str = Field(..., min_length=1)


class TaskResponse(BaseModel):
    project_title: str
    action_items: List[str]
