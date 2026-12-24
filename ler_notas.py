from config import cofre

if not cofre.exists():
    print("Não achei essa pasta, confira o caminho:", cofre)
else:
    notas = list(cofre.rglob("*.md"))
    print("Total de notas:", len(notas))

    total = 0
    for nota in notas:
        texto = nota.read_text(encoding="utf-8")
        palavras = texto.split()
        print(nota.stem, "-", len(palavras), "palavras")
        total = total + len(palavras)

    print("Total de palavras:", total)
