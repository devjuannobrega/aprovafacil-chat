from fastapi import APIRouter
from models.schemas import HealthResponse
from services.session_service import session_service
from services.knowledge_service import knowledge_service

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Verifica se a API está funcionando."""
    return HealthResponse(
        status="ok",
        active_sessions=session_service.count(),
        knowledge_loaded=knowledge_service.is_loaded()
    )
