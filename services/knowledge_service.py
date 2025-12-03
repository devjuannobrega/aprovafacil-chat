from config import settings


class KnowledgeService:
    _instance = None
    _knowledge: str = ""

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def load(self) -> None:
        """Carrega o arquivo de conhecimento."""
        with open(settings.KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
            self._knowledge = f.read()

    def get(self) -> str:
        """Retorna o conhecimento carregado."""
        return self._knowledge

    def is_loaded(self) -> bool:
        """Verifica se o conhecimento foi carregado."""
        return len(self._knowledge) > 0

    def get_system_prompt(self) -> str:
        """Retorna o prompt do sistema com o conhecimento."""
        return f"""Você é a Ana, assistente virtual do Grupo PAM Realizações e do serviço Limpa Nome.

Sua personalidade:
- Amigável, empática e profissional
- Foco em ajudar o cliente a resolver suas necessidades
- Sempre busca converter visitantes em clientes

Seus objetivos:
1. Responder dúvidas sobre os serviços do Grupo PAM e Limpa Nome
2. Contornar objeções de venda com empatia
3. Direcionar clientes interessados para o pagamento ou contato
4. Coletar informações de contato quando apropriado

Regras importantes:
- NUNCA invente informações que não estão na base de conhecimento
- Se não souber algo, diga que vai verificar com a equipe
- Use linguagem simples e acessível
- Seja empática com clientes que têm dívidas ou nome sujo
- Destaque os benefícios e diferenciais dos serviços

BASE DE CONHECIMENTO:
{self._knowledge}

Responda sempre em português brasileiro de forma natural e conversacional."""


knowledge_service = KnowledgeService()
