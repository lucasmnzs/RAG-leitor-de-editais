"""Passo 5: registra os 10 editais aprovados e grava o texto de cada página.

dados/editais.csv        uma linha por arquivo, com link oficial e impressão digital (vai para o repositório)
dados/texto/<id>.jsonl   uma linha por página (fica só neste computador)

"pagina" é a posição no arquivo PDF. O número impresso no rodapé pode ser outro.
"""
import csv
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

import pymupdf

from leitura import ler

sys.stdout.reconfigure(encoding="utf-8")
APROVADOS = {
    66: ("sefaz-ba", "ajuste", "Engenharia e ciência de dados, IA"),
    63: ("epagri", "ajuste", "Software e ciência de dados"),
    331: ("ancine", "ajuste", "Suporte de TI"),
    272: ("peixe-vivo", "ajuste", "Computação em nuvem"),
    306: ("serra-do-mel", "ajuste", "Software em nuvem"),
    143: ("etice-ce", "ajuste", "IA generativa"),
    71: ("receita-pr", "teste", "Análise e ciência de dados"),
    36: ("sao-bernardo", "teste", "Suporte de TI nas escolas"),
    373: ("banco-central", "teste", "Consultoria em segurança digital"),
    380: ("viamao", "teste", "Consultoria em LGPD"),
}


selecao = json.loads(Path("coleta/selecao.json").read_text(encoding="utf-8"))
fichas = {f["n"]: f for f in json.loads(Path(".local/fichas.json").read_text(encoding="utf-8"))}
Path("dados/texto").mkdir(parents=True, exist_ok=True)
linhas = []
for n, (ident, conjunto, objeto) in APROVADOS.items():
    f = fichas[n]
    cnpj, ano, seq = f["chave"]
    paginas = []
    for padrao in selecao[str(n)]:
        (caminho,) = Path("dados/pdf").glob(f"{n:03d}_*/{padrao}")
        doc_pncp = next(d for d in f["docs"] if d["sequencialDocumento"] == int(caminho.name[:2]))
        pdf = pymupdf.open(caminho)
        paginas += ler(ident, caminho.name, pdf)
        linhas.append({
            "id": ident, "conjunto": conjunto, "orgao": f["orgao"], "uf": f["uf"], "objeto": objeto,
            "arquivo": caminho.name, "paginas": len(pdf),
            "link_pncp": f"https://pncp.gov.br/app/editais/{cnpj}/{ano}/{seq}", "link_arquivo": doc_pncp["url"],
            "dentro_de_zip": "sim" if "." in caminho.name.split("_")[0] else "não",
            "data_acesso": datetime.fromtimestamp(caminho.stat().st_mtime).date().isoformat(),
            "sha256": hashlib.sha256(caminho.read_bytes()).hexdigest(),
        })
    Path(f"dados/texto/{ident}.jsonl").write_text(
        "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in paginas), encoding="utf-8")
    print(ident, conjunto, len(paginas), "páginas; não lidas:", [(p["arquivo"][:12], p["pagina"]) for p in paginas if not p["lida"]],
          "com imagem:", [(p["arquivo"][:5], p["pagina"]) for p in paginas if p["tem_imagem"]])
with open("dados/editais.csv", "w", newline="", encoding="utf-8") as arq:
    w = csv.DictWriter(arq, linhas[0].keys())
    w.writeheader()
    w.writerows(linhas)
print(len(linhas), "arquivos;", sum(l["paginas"] for l in linhas), "páginas")
