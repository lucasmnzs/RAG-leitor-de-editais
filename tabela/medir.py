"""Mede o roteamento. Uso: python tabela/medir.py prova/ajuste.json [--respostas]"""
import json
import sys
from collections import Counter
from pathlib import Path

from rota import rotear
from tabela import abrir, responder

sys.stdout.reconfigure(encoding="utf-8")
if "teste" in Path(sys.argv[1]).name:
    sys.exit("As perguntas do teste final só entram na etapa 6.")
perguntas = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
con, contas = abrir("ajuste"), Counter()
for q in perguntas:
    r = rotear(q["pergunta"])
    contas[q["caminho"], r["caminho"]] += 1
    certos = q["editais"]
    if certos and set(r["editais"]) != set(certos):
        contas["edital errado"] += 1
        print("EDITAL ERRADO", r["editais"], q["pergunta"])
    if r["caminho"] != q["caminho"] or q.get("campo") and r["campo"] != q["campo"]:
        contas["campo errado"] += r["caminho"] == q["caminho"]
        print(f"ERRO era {q['caminho']}/{q.get('campo')}, foi {r['caminho']}/{r['campo']} ({r['motivo']}): {q['pergunta']}")
    elif r["caminho"] == "tabela" and "--respostas" in sys.argv:
        s = responder(con, q["pergunta"], r)
        print(f"\n{q.get('id', '')} {q['pergunta']}\n  = {s['texto']}", *s["avisos"], sep="\n  ! ")
for certo in ("tabela", "rag"):
    total = sum(n for c, n in contas.items() if c[0] == certo)
    print(f"era {certo}: {contas[certo, certo]} de {total} no caminho certo |", {c[1]: n for c, n in contas.items() if c[0] == certo and c[1] != certo} or "sem erro")
print("campo errado:", contas["campo errado"], "| edital errado:", contas["edital errado"])
