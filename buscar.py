import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

from config import MODELO_BUSCA, banco

modelo = SentenceTransformerEmbeddingFunction(model_name=MODELO_BUSCA)
cliente = chromadb.PersistentClient(path=banco)
colecao = cliente.get_or_create_collection("notas_pt", embedding_function=modelo)


def buscar(pergunta):
    palavras = pergunta.lower().replace("?", "").split()
    achadas = []

    # 1. busca por palavra no título
    for nome in colecao.get()["ids"]:
        for palavra in nome.lower().split():
            if len(palavra) > 2 and palavra in palavras and nome not in achadas:
                achadas.append(nome)

    # 2. busca por significado
    resultado = colecao.query(query_texts=[pergunta], n_results=3)
    for nome in resultado["ids"][0]:
        if nome not in achadas:
            achadas.append(nome)

    return achadas[:5]


# só roda quando você executa este arquivo direto, não quando o assistente.py importa
if __name__ == "__main__":
    pergunta = input("O que você quer saber? ")
    for nome in buscar(pergunta):
        print("-", nome)
