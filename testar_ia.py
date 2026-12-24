from ollama import chat

from config import IA

pergunta = input("Pergunte algo: ")
resposta = chat(
    model=IA,
    messages=[{"role": "user", "content": pergunta}],
)
print(resposta.message.content)
