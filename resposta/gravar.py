"""Responde antes as perguntas prontas da tela, guarda no cache e grava resposta/prontas.json, sem nomes de pessoas. Uso: python resposta/gravar.py ajuste (leva perto de 40 min)"""
import json
import sqlite3
import sys

from perguntar import NOMES, RAIZ, ia, responder
from publicar import lista, tirar

cache = sqlite3.connect(RAIZ / "dados/cache.sqlite")
perguntas = [p for a in json.loads((RAIZ / "resposta/assuntos.json").read_text(encoding="utf-8")).values() for p in a["perguntas"]]
feitas, prontas = 0, {}
for edital in NOMES:
    for pergunta in perguntas:
        r = responder(sys.argv[1], pergunta, cache, edital)
        print(edital, r["situacao"], pergunta, flush=True)
        feitas += not r["do_cache"]
        if r["situacao"] != "falhou":
            prontas[f"{edital}|{pergunta}"] = {c: v for c, v in r.items() if c not in ("trechos", "do_cache", "lidos", "escritos")}
        if not r["do_cache"] and feitas % 8 == 0:  # devolve a memória que o Ollama acumula
            ia.descarregar()
texto = tirar(json.dumps(prontas, ensure_ascii=False, indent=1), lista())
(RAIZ / "resposta/prontas.json").write_text(texto, encoding="utf-8", newline="\n")
