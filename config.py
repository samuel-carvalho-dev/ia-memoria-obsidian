from pathlib import Path

IA = "gemma4:12b"
MODELO_BUSCA = "paraphrase-multilingual-MiniLM-L12-v2"

# Para usar o seu cofre, crie o arquivo caminho_cofre.txt com o caminho dele dentro.
# Sem esse arquivo, o programa usa as notas de exemplo.
pasta = Path(__file__).parent
arquivo_caminho = pasta / "caminho_cofre.txt"

if arquivo_caminho.exists():
    cofre = Path(arquivo_caminho.read_text(encoding="utf-8-sig").strip())
    banco = str(pasta / "banco")
else:
    cofre = pasta / "cofre-exemplo"
    banco = str(pasta / "banco-exemplo")

arquivo_memoria = cofre / "memoria.md"
