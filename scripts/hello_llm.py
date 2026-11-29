from datetime import datetime

from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool

from app.config import get_settings
from app.core.llm import build_chat_model

model = build_chat_model(get_settings())

# 1) Uma pergunta simples: lista de mensagens -> uma mensagem de resposta (AIMessage).
messages = [
    SystemMessage("Você responde em português, em uma frase curta."),
    HumanMessage("O que é um LLM?"),
]
answer = model.invoke(messages)
print("Resposta:", answer.text)
print("Tokens:", answer.usage_metadata)

# 2) Streaming: a resposta chega em pedaços (chunks), enquanto o modelo escreve.
print("\nStreaming: ", end="")
for chunk in model.stream([HumanMessage("Conte de 1 a 10 por extenso.")]):
    print(chunk.text, end="|", flush=True)
print()


# 3) Ferramentas: o @tool transforma uma função Python em algo que o modelo sabe pedir.


@tool
def get_current_time() -> str:
    """Retorna a data e a hora atuais."""
    return datetime.now().isoformat()


model_with_tools = model.bind_tools([get_current_time])
history: list[AnyMessage] = [HumanMessage("Que dia é hoje? Responda em uma frase.")]

first = model_with_tools.invoke(history)
print("\nO modelo pediu as ferramentas:", first.tool_calls)  # ele NÃO executa nada sozinho!
history.append(first)

for call in first.tool_calls:
    result = get_current_time.invoke(call["args"])  # nós executamos...
    print(f"Executando {call['name']}({call['args']}) -> {result}")
    history.append(ToolMessage(result, tool_call_id=call["id"]))  # ...e devolvemos o resultado

final = model_with_tools.invoke(history)
print("Resposta final:", final.text)
