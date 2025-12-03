from openai import OpenAI
from config import settings


class OpenAIService:
    _instance = None
    _client: OpenAI = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._client = OpenAI(api_key=settings.OPENAI_API_KEY)
        return cls._instance

    def chat(self, messages: list[dict]) -> str:
        """Envia mensagens para o modelo e retorna a resposta."""
        response = self._client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=messages,
            temperature=settings.OPENAI_TEMPERATURE,
            max_tokens=settings.OPENAI_MAX_TOKENS
        )
        return response.choices[0].message.content


openai_service = OpenAIService()
