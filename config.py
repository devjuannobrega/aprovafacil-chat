import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # OpenAI
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    OPENAI_MAX_TOKENS: int = int(os.getenv("OPENAI_MAX_TOKENS", "1000"))
    OPENAI_TEMPERATURE: float = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))

    # Session
    SESSION_TTL: int = int(os.getenv("SESSION_TTL", "1800"))  # 30 minutos

    # Paths
    BASE_DIR: str = os.path.dirname((os.path.abspath(__file__)))
    KNOWLEDGE_FILE: str = os.path.join(BASE_DIR, "knowledge-grupo-pam-completo.txt")


settings = Settings()
