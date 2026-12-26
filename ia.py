"""Fala com a IA local, pelo Ollama. É o único arquivo que conhece o Ollama."""
import json
import urllib.request

ENDERECO = "http://127.0.0.1:11434"
MODELO = "qwen3:4b"  # escreve as respostas


def pedir(caminho, corpo=None):
    req = urllib.request.Request(ENDERECO + caminho, json.dumps(corpo).encode() if corpo else None, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=300))


def vetores(textos):
    return pedir("/api/embed", {"model": "bge-m3", "input": textos, "truncate": False})["embeddings"]


def conversar(pedido):
    """Devolve o texto escrito e quantos tokens o modelo leu e escreveu."""
    r = pedir("/api/chat", pedido)
    return {"conteudo": r["message"]["content"], "lidos": r["prompt_eval_count"], "escritos": r["eval_count"]}


def versao(nome):
    """Muda quando os pesos do modelo mudam, mesmo que o nome continue igual."""
    return next(m["digest"] for m in pedir("/api/tags")["models"] if m["name"] == nome)


def descarregar():
    """O Ollama vai enchendo a memória. Descarregar o modelo devolve."""
    pedir("/api/generate", {"model": MODELO, "keep_alive": 0})
