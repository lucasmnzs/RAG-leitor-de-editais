"""Fala com a IA: a local (Ollama) ou a da Cloudflare, se as duas chaves dela estiverem no ambiente."""
import json
import os
import re
import urllib.request

LOCAL = "http://127.0.0.1:11434"
NUVEM = "https://api.cloudflare.com"


def online():
    return bool(os.environ.get("CLOUDFLARE_ACCOUNT_ID") and os.environ.get("CLOUDFLARE_API_TOKEN"))


def modelo():
    return "@cf/google/gemma-4-26b-a4b-it" if online() else "qwen3:4b"


def pedir(url, corpo=None, cabecalhos={}):
    req = urllib.request.Request(url, json.dumps(corpo).encode() if corpo else None, {"Content-Type": "application/json", **cabecalhos})
    return json.load(urllib.request.urlopen(req, timeout=300))


def cloudflare(caminho, corpo):
    url = f"{NUVEM}/client/v4/accounts/{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/{caminho}"
    return pedir(url, corpo, {"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"], "User-Agent": "leitor-de-editais"})


def vetores(textos):
    """O mesmo modelo, bge-m3, nos dois lugares."""
    if online():
        return cloudflare("run/@cf/baai/bge-m3", {"text": textos})["result"]["data"]
    return pedir(LOCAL + "/api/embed", {"model": "bge-m3", "input": textos, "truncate": False})["embeddings"]


def conversar(pedido):
    """Recebe o pedido no formato do Ollama. Devolve o texto escrito e quantos tokens leu e escreveu."""
    if not online():
        r = pedir(LOCAL + "/api/chat", pedido)
        return {"conteudo": r["message"]["content"], "lidos": r["prompt_eval_count"], "escritos": r["eval_count"]}
    # o formato vai nos dois lugares: no pedido e por escrito, porque a Cloudflare não garante que o modelo o siga
    formato = "\n\nResponda só com um JSON neste formato: " + json.dumps(pedido["format"], ensure_ascii=False)
    regras, pergunta = pedido["messages"]
    r = cloudflare("v1/chat/completions", {
        "model": pedido["model"], "messages": [regras | {"content": regras["content"] + formato}, pergunta], "temperature": 0, "seed": pedido["options"]["seed"],
        "max_completion_tokens": pedido["options"]["num_predict"], "chat_template_kwargs": {"enable_thinking": False},
        "response_format": {"type": "json_schema", "json_schema": {"name": "resposta", "schema": pedido["format"]}}})
    texto = r["choices"][0]["message"]["content"] or ""
    achado = re.search(r"\{.*\}", texto, re.S)  # às vezes o JSON vem entre crases
    return {"conteudo": achado.group(0) if achado else texto, "lidos": r["usage"]["prompt_tokens"], "escritos": r["usage"]["completion_tokens"]}


def versao(nome):
    """Muda quando os pesos do modelo local mudam. A Cloudflare não informa isso."""
    return nome if online() else next(m["digest"] for m in pedir(LOCAL + "/api/tags")["models"] if m["name"] == nome)


def descarregar():
    """O Ollama vai enchendo a memória. Descarregar o modelo devolve."""
    if not online():
        pedir(LOCAL + "/api/generate", {"model": modelo(), "keep_alive": 0})
