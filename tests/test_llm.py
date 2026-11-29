from langchain_openai import ChatOpenAI

from app.core.llm import build_chat_model


def test_build_chat_model_uses_settings(settings):
    model = build_chat_model(settings)
    assert isinstance(model, ChatOpenAI)
    assert model.model_name == settings.llm_model
    # A chave continua protegida dentro do objeto:
    assert "sk-test" not in repr(model)
