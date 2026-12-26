"""Responde antes as perguntas prontas da tela e guarda no cache. Uso: python resposta/gravar.py ajuste (leva perto de 40 min)"""
import json
import sqlite3
import sys

from perguntar import NOMES, RAIZ, ia, responder

cache = sqlite3.connect(RAIZ / "dados/cache.sqlite")
perguntas = [p for a in json.loads((RAIZ / "resposta/assuntos.json").read_text(encoding="utf-8")).values() for p in a["perguntas"]]
feitas = 0
for edital in NOMES:
    for pergunta in perguntas:
        r = responder(sys.argv[1], pergunta, cache, edital)
        print(edital, r["situacao"], pergunta, flush=True)
        feitas += not r["do_cache"]
        if not r["do_cache"] and feitas % 8 == 0:  # devolve a memória que o Ollama acumula
            ia.descarregar()
