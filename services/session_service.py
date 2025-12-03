import time
import uuid
from config import settings
from services.knowledge_service import knowledge_service


class SessionService:
    _instance = None
    _sessions: dict[str, dict] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def _cleanup_expired(self) -> None:
        """Remove sessões expiradas."""
        now = time.time()
        expired = [
            sid for sid, data in self._sessions.items()
            if now - data["last_activity"] > settings.SESSION_TTL
        ]
        for sid in expired:
            del self._sessions[sid]

    def get_or_create(self, session_id: str | None) -> tuple[str, list]:
        """Obtém ou cria uma sessão."""
        self._cleanup_expired()

        if session_id and session_id in self._sessions:
            self._sessions[session_id]["last_activity"] = time.time()
            return session_id, self._sessions[session_id]["messages"]

        new_id = session_id or str(uuid.uuid4())
        self._sessions[new_id] = {
            "messages": [{"role": "system", "content": knowledge_service.get_system_prompt()}],
            "last_activity": time.time()
        }
        return new_id, self._sessions[new_id]["messages"]

    def delete(self, session_id: str) -> bool:
        """Remove uma sessão."""
        if session_id in self._sessions:
            del self._sessions[session_id]
            return True
        return False

    def count(self) -> int:
        """Retorna o número de sessões ativas."""
        self._cleanup_expired()
        return len(self._sessions)

    def clear_all(self) -> None:
        """Remove todas as sessões."""
        self._sessions.clear()


session_service = SessionService()
