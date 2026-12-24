import os
from datetime import datetime
from urllib.parse import quote

from ollama import chat

from buscar import buscar, colecao
from config import IA, arquivo_memoria, cofre


def abrir_no_obsidian(nome):
    if os.name != "nt":  # "nt" é o Windows; em outros sistemas, não abre
        return
    for arquivo in cofre.rglob("*.md"):
        if arquivo.stem == nome:
            os.startfile("obsidian://open?path=" + quote(str(arquivo), safe=""))
            return


# lê o que foi conversado em outros dias
memoria = ""
if arquivo_memoria.exists():
    memoria = arquivo_memoria.read_text(encoding="utf-8")[-2000:]

if colecao.count() == 0:
    print("O banco está vazio. Rode antes: py guardar_notas.py")
    raise SystemExit

conversa = []
print("Assistente pronto! Digite sair para terminar.")

while True:
    pergunta = input("\nVocê: ").strip()
    if pergunta.lower() == "sair":
        break
    if pergunta == "":
        continue

    print("\nBuscando nas suas notas...")
    achadas = buscar(pergunta)
    contexto = ""
    for nome in achadas:
        print("  -", nome)
        nota = colecao.get(ids=[nome])
        contexto = contexto + f"\n### Nota: {nome}\n" + nota["documents"][0]
    abrir_no_obsidian(achadas[0])

    instrucoes = f"""Você é meu assistente de notas. Responda em português, de forma simples e curta.
Use primeiro as notas abaixo e ignore as que não tiverem relação com a pergunta.
No fim, escreva "Fonte:" e o nome das notas que você usou de verdade.
Se as notas não tiverem a resposta, avise "Isso não está nas suas notas" e responda com o que você sabe.

MEMÓRIA DE CONVERSAS ANTERIORES:
{memoria}

NOTAS:
{contexto}"""

    conversa.append({"role": "user", "content": pergunta})
    print("\nAssistente: ", end="")
    texto = ""
    mensagens = [{"role": "system", "content": instrucoes}] + conversa[-5:]
    for parte in chat(model=IA, messages=mensagens, stream=True):
        pedaco = parte.message.content or ""
        print(pedaco, end="", flush=True)
        texto = texto + pedaco
    print()
    conversa.append({"role": "assistant", "content": texto})

# ao sair, guarda um resumo da conversa
if conversa:
    print("\nGuardando a memória...")
    pedido = "Resuma em até 4 tópicos curtos o que eu perguntei e aprendi nesta conversa. Escreva só os tópicos."
    resumo = chat(model=IA, messages=conversa + [{"role": "user", "content": pedido}])
    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    with arquivo_memoria.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"\n## {data}\n{resumo.message.content}\n")
    print("Pronto! Está em memoria.md, no seu cofre.")
