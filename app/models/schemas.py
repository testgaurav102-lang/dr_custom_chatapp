
from pydantic import BaseModel
from typing import List

class DocumentRequest(BaseModel):
    content: str
    task: str = "summarize"

class DocumentResponse(BaseModel):
    task: str
    result: str

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatResponse(BaseModel):
    answer: str
    history: List[ChatMessage]
