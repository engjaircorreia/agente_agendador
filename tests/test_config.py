from app.config import Settings


def test_settings_reads_environment(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-abc")
    monkeypatch.setenv("SESSION_SECRET", "xyz")
    monkeypatch.setenv("LLM_MODEL", "modelo-x")

    settings = Settings(_env_file=None)

    assert settings.llm_model == "modelo-x"
    assert settings.openai_api_key.get_secret_value() == "sk-abc"
    # SecretStr esconde o valor quando impresso (não vaza em logs):
    assert "sk-abc" not in str(settings.openai_api_key)
    assert settings.timezone == "America/Sao_Paulo"
