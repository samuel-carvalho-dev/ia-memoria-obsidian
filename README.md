![ia-memoria-obsidian: responde com as suas notas e mostra de onde tirou](imagens/capa.svg)

# Assistente de IA com notas do Obsidian

Um assistente que responde perguntas usando as minhas notas do [Obsidian](https://obsidian.md) e diz de qual nota tirou a resposta. A IA roda no próprio computador, então as notas não são enviadas para nenhum serviço na nuvem.

 ![Assistente respondendo com a fonte](demo.gif) 

## O que ele faz

- Busca as notas ligadas à pergunta, por palavra no título e por significado.
- Responde em português e cita as notas que usou.
- Avisa quando a resposta não está nas notas.
- Abre a nota encontrada no Obsidian (no Windows).
- Guarda um resumo de cada conversa em `memoria.md` e lembra dele na próxima vez.

## Como funciona

```mermaid
flowchart TD
    A[Notas em Markdown] -->|guardar_notas.py| B[(ChromaDB)]
    C[Pergunta] --> D[Busca por título e por significado]
    B --> D
    D --> E[Notas encontradas]
    M[memoria.md] --> F
    C --> F[Gemma 4 no Ollama]
    E --> F
    F --> G[Resposta com a fonte]
    G -->|resumo ao sair| M
```

Essa técnica se chama **RAG** (*Retrieval-Augmented Generation*): o programa busca os textos certos primeiro e só depois pede para a IA responder com base neles.

## Tecnologias

| Ferramenta | Para que serve aqui |
|---|---|
| Python | Junta todas as partes |
| ChromaDB | Banco de dados vetorial, que guarda as notas e busca por significado |
| Sentence Transformers | Transforma os textos em números que representam o significado |
| Ollama e Gemma 4 12B | Rodam a IA no computador |
| Obsidian | Onde as notas são escritas |

## Como rodar

Você precisa do [Python](https://www.python.org/downloads/) e do [Ollama](https://ollama.com/download). Usei Windows, Python 3.14 e uma placa de vídeo com 12 GB. O modelo de IA ocupa cerca de 8 GB. Em um computador mais simples, troque a variável `IA` no `config.py` por um modelo menor.

```
git clone https://github.com/samuel-carvalho-dev/ia-memoria-obsidian.git
cd ia-memoria-obsidian
py -m pip install -r requirements.txt
ollama pull gemma4:12b
py guardar_notas.py
py assistente.py
```

No Linux e no Mac, use `python3` no lugar de `py`.

### Perguntas para testar

O repositório traz um cofre de exemplo com notas de suporte de TI do Café Aurora, uma empresa fictícia. Como a empresa não existe, a IA só acerta se usar as notas:

- Qual é o IP da impressora do caixa?
- Por que a internet ficava lenta à noite?
- Qual é a capital da Austrália? (não está nas notas, e ele deve avisar)

### Usar o seu próprio cofre

Crie um arquivo chamado `caminho_cofre.txt` na pasta do projeto, com o caminho do seu cofre dentro, e rode `py guardar_notas.py` de novo. Esse arquivo, o banco e a memória ficam fora do GitHub por causa do `.gitignore`.

Para a nota abrir sozinha, a pasta precisa estar aberta como cofre no Obsidian.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `config.py` | Guarda o caminho do cofre e os modelos usados |
| `ler_notas.py` | Conta as notas e as palavras do cofre |
| `guardar_notas.py` | Salva as notas no banco vetorial |
| `buscar.py` | Mostra as notas mais ligadas a uma pergunta |
| `testar_ia.py` | Conversa com a IA sem usar as notas |
| `assistente.py` | Junta a busca, a IA e a memória |

## O que aprendi resolvendo problemas

- **O modelo de busca padrão errava em português.** Troquei por um modelo multilíngue.
- **A busca por significado confundiu "OSINT" com "OSI".** Siglas parecidas enganam o modelo, então juntei a busca por palavra no título. Isso se chama busca híbrida.
- **Uma versão nova da biblioteca `tokenizers` quebrava o ChromaDB.** Por isso o `requirements.txt` limita a versão.

## Limitações

- Cada nota entra inteira no banco. Notas longas precisariam ser divididas em partes.
- Duas notas com o mesmo nome em pastas diferentes dão erro ao guardar.
- Uma nota apagada do cofre continua no banco até a pasta `banco` ser apagada e gerada de novo.
- A IA pode errar, por isso vale conferir a nota citada.

## Sobre o projeto

Feito por [Samuel Carvalho](https://github.com/samuel-carvalho-dev), estudante de Ciência da Computação, para aprender Python, bancos vetoriais e IA local. Usei o Claude como tutor e para escrever parte do código.
