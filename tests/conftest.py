import pytest
from pathlib import Path
from app.config import Settings


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        _env_file=None,  # type: ignore[call-arg]
        openai_api_key="sk-test",  # type: ignore[arg-type]
        session_secret="segredo-de-teste",  # type: ignore[arg-type]
        database_url=f"sqlite:///{tmp_path}/test.db",
        google_token_file=tmp_path / "nao-existe.json",
    )
