from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ChatResponse(BaseModel):
    response: str
    session_id: str


class SessionResponse(BaseModel):
    status: str
    session_id: str | None = None


class HealthResponse(BaseModel):
    status: str
    active_sessions: int
    knowledge_loaded: bool
