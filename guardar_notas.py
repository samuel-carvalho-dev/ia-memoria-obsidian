import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

from config import MODELO_BUSCA, arquivo_memoria, banco, cofre

modelo = SentenceTransformerEmbeddingFunction(model_name=MODELO_BUSCA)
cliente = chromadb.PersistentClient(path=banco)
colecao = cliente.get_or_create_collection("notas_pt", embedding_function=modelo)

nomes = []
textos = []
for nota in cofre.rglob("*.md"):
    if nota == arquivo_memoria:  # a memória já vai direto para a IA
        continue
    nomes.append(nota.stem)
    textos.append(nota.read_text(encoding="utf-8"))

if nomes:
    colecao.upsert(ids=nomes, documents=textos)
    print("Notas guardadas:", colecao.count())
else:
    print("Não achei notas nesta pasta, confira o caminho:", cofre)
