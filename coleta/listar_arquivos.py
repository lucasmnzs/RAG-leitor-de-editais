"""Passo 2: lista os documentos publicados de cada candidato. Uso: listar_arquivos.py 66 88 71

Uma chamada por vez, com pausa: com três ao mesmo tempo o portal respondeu 429 (pedidos demais).
"""
import json
import sys
import time
from pathlib import Path

from pncp import arquivos

sys.stdout.reconfigure(encoding="utf-8")
SAIDA = Path(".local/fichas.json")
todos = json.loads(Path(".local/candidatos.json").read_text(encoding="utf-8"))
fichas = {f["n"]: f for f in json.loads(SAIDA.read_text(encoding="utf-8")) if "docs" in f} if SAIDA.exists() else {}

for n in map(int, sys.argv[1:]):
    if n in fichas:
        continue
    i = todos[n]
    chave = [i["orgao_cnpj"], i["ano"], i["numero_sequencial"]]
    try:
        docs = arquivos(*chave)
    except Exception as e:
        print(n, i["orgao_nome"], "ERRO", e, flush=True)
        continue
    fichas[n] = {"n": n, "chave": chave, "orgao": i["orgao_nome"], "uf": i["uf"], "docs": docs}
    SAIDA.write_text(json.dumps(list(fichas.values()), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n## {n} {i['uf']} {i['orgao_nome'][:50]} | {' '.join(i['description'].split())[:220]}")
    for d in docs:
        print("   ", d["sequencialDocumento"], d["tipoDocumentoNome"], "|", d["titulo"], "|",
              d["dataPublicacaoPncp"][:10], "" if d.get("statusAtivo", True) else "INATIVO", flush=True)
    time.sleep(1.2)
