"""Mede se o trecho certo chega entre os primeiros. Uso: python busca/medir.py ajuste [forma ...]

O edital certo é dado. A escolha do edital é medida em tabela/medir.py.
"""
import json
import re
import sqlite3
import sys
import time
from pathlib import Path

from buscar import CANDIDATOS, FORMAS, buscar

sys.stdout.reconfigure(encoding="utf-8")
conjunto, formas = sys.argv[1], sys.argv[2:] or FORMAS
if conjunto == "teste":
    sys.exit("As perguntas do teste final só entram na etapa 6.")
QUANTOS = (5, 8)  # quantos trechos iriam para o modelo


def junto(t):
    return re.sub(r"\s+", "", t).lower()


con = sqlite3.connect(f"dados/indice_{conjunto}.sqlite")
trechos = {n: (a, p, junto(t)) for n, a, p, t in con.execute("SELECT id, arquivo, pagina, texto FROM trechos")}
casos = []  # cada pergunta de texto, com suas provas separadas por edital
for q in json.loads(Path(f"prova/{conjunto}.json").read_text(encoding="utf-8")):
    provas = [p for p in q["provas"] if "portal" not in p]
    if q["caminho"] == "rag" and provas and q["tipo"] != "Não está no edital":
        casos.append((q, provas))

saida = {}
for forma in formas:
    buscar(con, casos[0][0]["editais"][0], casos[0][0]["pergunta"], forma)  # aquece, para não contar a carga do modelo
    saida[forma] = {}
    for q, provas in casos:
        inicio = time.time()
        achados = {e: buscar(con, e, q["pergunta"], forma, CANDIDATOS) for e in {p.get("edital", q["editais"][0]) for p in provas}}
        tempo = time.time() - inicio
        posicoes = []
        for p in provas:
            lista = achados[p.get("edital", q["editais"][0])]
            posicoes.append(next((i for i, n in enumerate(lista, 1) if trechos[n][:2] == (p["arquivo"], p["pagina"])
                                  and junto(p["trecho"]) in trechos[n][2]), None))
        saida[forma][q["id"]] = {"tipo": q["tipo"], "posicoes": posicoes, "segundos": round(tempo / len(achados), 2)}

    r = saida[forma].values()
    meio = sorted(x["segundos"] for x in r)[len(r) // 2]
    for k in QUANTOS:
        dentro = [[bool(i and i <= k) for i in x["posicoes"]] for x in r]
        print(f"{forma:11} {k} trechos | todas as provas: {sum(map(all, dentro))}/{len(r)} | ao menos uma: {sum(map(any, dentro))}/{len(r)}"
              f" | provas achadas: {sum(map(sum, dentro))}/{sum(map(len, dentro))} | tempo mediano: {meio} s", flush=True)
if len(formas) == len(FORMAS):
    Path(f"busca/resultado-{conjunto}.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
