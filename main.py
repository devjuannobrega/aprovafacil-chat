from contextlib import asynccontextmanager
from fastapi import FastAPI
from services.knowledge_service import knowledge_service
from services.session_service import session_service
from controllers import chat_controller, session_controller, health_controller


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    knowledge_service.load()
    print(f"Knowledge carregado: {len(knowledge_service.get())} caracteres")
    yield
    # Shutdown
    session_service.clear_all()


app = FastAPI(
    title="Assistente Grupo PAM",
    description="API de chat para atendimento ao cliente",
    version="1.0.0",
    lifespan=lifespan
)

# Registra os routers
app.include_router(chat_controller.router)
app.include_router(session_controller.router)
app.include_router(health_controller.router)
