from fastapi import APIRouter, HTTPException
from models.schemas import ChatRequest, ChatResponse
from services.session_service import session_service
from services.openai_service import openai_service

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """Envia uma mensagem e recebe a resposta da IA."""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Mensagem vazia")

    session_id, messages = session_service.get_or_create(request.session_id)
    messages.append({"role": "user", "content": request.message})

    try:
        assistant_message = openai_service.chat(messages)
        messages.append({"role": "assistant", "content": assistant_message})

        return ChatResponse(response=assistant_message, session_id=session_id)

    except Exception as e:
        messages.pop()
        raise HTTPException(status_code=500, detail=str(e))
