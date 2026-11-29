from functools import lru_cache
from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- LLM ---
    openai_api_key: SecretStr
    llm_model: str = "gpt-5-mini"
    agent_max_iterations: int = 10  # máximo de chamadas ao modelo por mensagem

    # --- Geral ---
    timezone: str = "America/Sao_Paulo"
    log_level: str = "INFO"
    database_url: str = "sqlite:///./data/agente.db"
    checkpoint_db_path: Path = Path("data/checkpoints.db")  # histórico das conversas (LangGraph)

    # --- Web / sessão ---
    session_secret: SecretStr
    session_max_age_hours: int = 12
    cookie_secure: bool = False  # True em produção (HTTPS)

    # --- Google Calendar ---
    google_client_secret_file: Path = Path("secrets/google_client_secret.json")
    google_token_file: Path = Path("secrets/google_token.json")
    google_calendar_id: str = "primary"

    # --- Notion ---
    notion_token: SecretStr | None = None
    notion_root_page_id: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
