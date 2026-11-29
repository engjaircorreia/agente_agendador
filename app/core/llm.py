from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI
from app.config import Settings


def build_chat_model(settings: Settings) -> BaseChatModel:
    return ChatOpenAI(
        model=settings.llm_model,
        api_key=settings.openai_api_key,  # aceita SecretStr direto: a chave não vaza em logs
        stream_usage=True,  # inclui a contagem de tokens também no modo streaming
        max_retries=2,  # tenta de novo em erros temporários (rede, limite de taxa)
        timeout=60,
    )
