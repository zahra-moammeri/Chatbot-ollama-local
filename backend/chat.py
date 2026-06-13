from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Dict

from AI import chatbot

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatBase(BaseModel):
    message: str
    history: List[Dict[str, str]] = []
    model: str


@router.post("")
def chat(request: ChatBase):
    try:
        chat = chatbot.chat(
            message=request.message,
            history=request.history
            )
        
        return StreamingResponse(
            chat, 
            media_type="text/plain"
        )
    
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=str(e))

