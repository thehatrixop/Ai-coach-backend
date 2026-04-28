from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_service import get_ai_response

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    user_id: int   # NEW

@router.post("/chat")
async def chat(request: ChatRequest):
    response = get_ai_response(request.message, request.user_id)
    return {"response": response}