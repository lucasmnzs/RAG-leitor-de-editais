"""Gera a folha de revisão a partir do gabarito. Uso: python prova/gerar_revisao.py ajuste"""
import csv
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
conjunto = sys.argv[1]
saida = Path(f"prova/revisao-{conjunto}.md")
if saida.exists() and "[x] conferida" in saida.read_text(encoding="utf-8").lower():
    sys.exit(f"{saida} já tem perguntas marcadas como conferidas. Não vou apagar.")

perguntas = json.loads(Path(f"prova/{conjunto}.json").read_text(encoding="utf-8"))
editais = [l for l in csv.DictReader(open("dados/editais.csv", encoding="utf-8")) if l["conjunto"] == conjunto]
orgaos = {l["id"]: (l["orgao"], l["link_pncp"]) for l in editais}

linhas = [f"# Revisão: {len(perguntas)} perguntas de {conjunto}", "",
          "Escritas pelo Claude. **Ainda não conferidas pelo Lucas.** A página é a posição no arquivo PDF, "
          "não o número impresso nela.", "",
          "Troque `[ ]` por `[x]` quando conferir. Se algo estiver errado, escreva ao lado.", ""]


def bloco(q):
    linhas.extend([f"### {q['id']}. {q['pergunta']}", "",
                   f"- **Tipo:** {q['tipo']}. **Caminho:** {'RAG' if q['caminho'] == 'rag' else 'tabela'}",
                   f"- **Resposta certa:** {q['resposta']}",
                   f"- **Para valer como certa, precisa ter:** {'; '.join(q['obrigatorio'])}"])
    onde = []
    for p in q["provas"]:
        if "portal" in p:
            onde.append(f"  - Portal, {p['portal']}, campo `{p['campo']}`: {p['valor']}")
        else:
            nota = " (página é imagem)" if p.get("imagem") else ""
            onde.append(f"  - `{p['arquivo']}`, página {p['pagina']}{nota}: \"{p['trecho']}\"")
    if q.get("grupo") or q.get("calculo"):
        campo = (q.get("grupo") or q["calculo"])["campo"]
        onde.append(f"  - Tabela `dados/portal_{conjunto}.csv`, coluna `{campo}`")
    if q.get("ausentes"):
        onde.append("  - Procure no PDF inteiro (Ctrl+F). O programa não achou: " + ", ".join(f"`{a}`" for a in q["ausentes"]))
    linhas.extend(["- **Onde conferir:**", *onde, "- [ ] Conferida", ""])


for id_, (orgao, link) in orgaos.items():
    linhas.extend([f"## {id_}: {orgao.title()}", "", f"[Abrir no PNCP]({link})", ""])
    for q in perguntas:
        if q["editais"] == [id_]:
            bloco(q)
linhas.extend(["## Perguntas que juntam vários editais", ""])
for q in perguntas:
    if len(q["editais"]) > 1:
        bloco(q)
saida.write_text("\n".join(linhas), encoding="utf-8", newline="\n")
print(saida, "com", sum(l.startswith("### ") for l in linhas), "perguntas")
