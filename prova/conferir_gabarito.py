"""Confere o gabarito contra os textos e o portal. Uso: python prova/conferir_gabarito.py ajuste

Prova que o trecho existe na página citada. Não prova que a resposta está certa: isso é com quem revisa.
"""
import csv
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
conjunto = sys.argv[1]
perguntas = json.loads(Path(f"prova/{conjunto}.json").read_text(encoding="utf-8"))
portal = {l["id"]: l for l in csv.DictReader(open(f"dados/portal_{conjunto}.csv", encoding="utf-8"))}
permitidos = {l["id"] for l in csv.DictReader(open("dados/editais.csv", encoding="utf-8")) if l["conjunto"] == conjunto}


def junto(t):
    return re.sub(r"\s+", "", t).lower()  # quebra de linha e espaço não contam


textos = {e: [json.loads(l) for l in open(f"dados/texto/{e}.jsonl", encoding="utf-8")] for e in permitidos}
erros = 0
for q in perguntas:
    falhas = [] if set(q["editais"]) <= permitidos else ["edital de outro conjunto"]
    a_mao = 0
    for p in q["provas"]:
        if "portal" in p:
            if portal[p["portal"]][p["campo"]] != p["valor"]:
                falhas.append(f"portal: {p['campo']}")
            if p.get("maior_do_grupo") and float(p["valor"]) != max(float(l["valor_estimado"]) for l in portal.values()):
                falhas.append("não é o maior valor")
            continue
        pagina = [t["texto"] for t in textos[p.get("edital", q["editais"][0])] if (t["arquivo"], t["pagina"]) == (p["arquivo"], p["pagina"])]
        if p.get("imagem"):
            a_mao += 1
        elif not pagina or junto(p["trecho"]) not in junto(pagina[0]):
            falhas.append(f"trecho não achado na p. {p['pagina']}")
    if g := q.get("grupo"):  # a lista da resposta tem de ser exatamente esta
        if {i for i, l in portal.items() if l[g["campo"]] in g["valores"]} != set(g["ids"]):
            falhas.append("grupo não bate com o portal")
    if c := q.get("calculo"):
        coluna = [l[c["campo"]] for l in portal.values()]
        certo = f"{sum(map(float, coluna)):.2f}" if c["conta"] == "soma" else max(coluna)
        if certo != c["valor"]:
            falhas.append(f"conta deu {certo}")
    for termo in q.get("ausentes", []):
        if any(re.search(termo, t["texto"]) for t in textos[q["editais"][0]]):
            falhas.append(f"termo aparece no edital: {termo}")
    erros += bool(falhas)
    print(q["id"], "ERRO " + "; ".join(falhas) if falhas else "ok", f"({a_mao} imagem para conferir a olho)" if a_mao else "")
print(len(perguntas), "perguntas;", erros, "com erro")
sys.exit(bool(erros))
