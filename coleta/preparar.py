"""Baixa os editais de dados/editais.csv pelos links oficiais e grava o texto de cada página.

Uso: python coleta/preparar.py ajuste [pasta]    (a pasta padrão é dados/texto)
Só aceita o arquivo se a impressão digital (sha256) for a mesma que o projeto usou.
"""
import csv
import hashlib
import io
import json
import sys
import time
import zipfile
from functools import cache
from pathlib import Path

import pymupdf

from leitura import ler
from pncp import baixar

sys.stdout.reconfigure(encoding="utf-8")
conjunto, pasta = sys.argv[1], Path(sys.argv[2] if len(sys.argv) > 2 else "dados/texto")


@cache
def do_portal(link):
    time.sleep(1)  # o portal recusa muitos pedidos seguidos
    return baixar(link)[0]


def procurar(dados, sha):
    """O próprio arquivo ou um de dentro do ZIP, reconhecido pela impressão digital."""
    if hashlib.sha256(dados).hexdigest() == sha:
        return dados
    if dados[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(dados)) as z:
            for item in z.infolist():
                if not item.is_dir() and item.file_size < 60_000_000 and (achado := procurar(z.read(item), sha)):
                    return achado


paginas = {}
for l in csv.DictReader(open("dados/editais.csv", encoding="utf-8")):
    if l["conjunto"] == conjunto:
        dados = procurar(do_portal(l["link_arquivo"]), l["sha256"])
        if not dados:
            sys.exit(f"{l['id']}: o arquivo {l['arquivo']} mudou no portal. As respostas e o gabarito podem não valer mais.")
        paginas.setdefault(l["id"], []).extend(ler(l["id"], l["arquivo"], pymupdf.open(stream=dados, filetype="pdf")))
        print(l["id"], l["arquivo"], "ok", flush=True)
pasta.mkdir(parents=True, exist_ok=True)
for ident, ps in paginas.items():
    (pasta / f"{ident}.jsonl").write_text("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in ps), encoding="utf-8")
