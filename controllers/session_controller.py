from fastapi import APIRouter, HTTPException
from models.schemas import SessionResponse
from services.session_service import session_service

router = APIRouter(prefix="/session", tags=["Session"])


@router.delete("/{session_id}", response_model=SessionResponse)
async def delete_session(session_id: str):
    """Encerra uma sessão."""
    if session_service.delete(session_id):
        return SessionResponse(status="deleted", session_id=session_id)
    raise HTTPException(status_code=404, detail="Sessão não encontrada")
