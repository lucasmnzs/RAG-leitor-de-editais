"""Passo 3: baixa os documentos escolhidos. Uso: baixar_editais.py 66:1 70:1,3,17

Cada edital ganha uma pasta em dados/pdf/. Arquivos ZIP são abertos e guardados sem as pastas internas.
"""
import io
import json
import re
import sys
import time
import unicodedata
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pncp import baixar

sys.stdout.reconfigure(encoding="utf-8")
fichas = {f["n"]: f for f in json.loads(Path(".local/fichas.json").read_text(encoding="utf-8"))}


def limpo(texto, tamanho=60):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9.]+", "-", texto).strip("-.")[:tamanho]


def abrir_zip(dados, pasta, prefixo, nivel=0):
    with zipfile.ZipFile(io.BytesIO(dados)) as z:
        for k, item in enumerate(z.infolist()):
            if item.is_dir() or item.file_size > 60_000_000:
                continue
            conteudo, nome = z.read(item), Path(item.filename)
            if nome.suffix.lower() == ".zip" and nivel < 2:
                abrir_zip(conteudo, pasta, f"{prefixo}.{k}", nivel + 1)
            else:
                (pasta / f"{prefixo}.{k}_{limpo(nome.stem)}{nome.suffix.lower()}").write_bytes(conteudo)


def um(tarefa):
    n, seq = tarefa
    f = fichas[n]
    d = next(d for d in f["docs"] if d["sequencialDocumento"] == seq)
    pasta = Path("dados/pdf") / f"{n:03d}_{f['uf']}_{limpo(f['orgao'], 40)}"
    pasta.mkdir(parents=True, exist_ok=True)
    if any(pasta.glob(f"{seq:02d}_*")) or any(pasta.glob(f"{seq:02d}.*")):
        return f"{n}:{seq} já baixado"
    try:
        dados, _ = baixar(d["url"])
    except Exception as e:
        return f"{n}:{seq} FALHOU {e}"
    time.sleep(1)
    if dados[:2] == b"PK" and not d["titulo"].lower().endswith((".docx", ".xlsx")):
        nomes = zipfile.ZipFile(io.BytesIO(dados)).namelist()
        if "[Content_Types].xml" not in nomes:
            abrir_zip(dados, pasta, f"{seq:02d}")
            return f"{n}:{seq} zip com {len(nomes)} itens"
    fim = ".pdf" if b"%PDF" in dados[:1024] else (Path(d["titulo"]).suffix.lower() or ".bin")
    (pasta / f"{seq:02d}_{limpo(d['titulo'].removesuffix('.pdf'))}{fim}").write_bytes(dados)
    return f"{n}:{seq} {fim} {len(dados) // 1024} KB"


tarefas = [(int(a.split(":")[0]), int(s)) for a in sys.argv[1:] for s in a.split(":")[1].split(",")]
with ThreadPoolExecutor(2) as ex:
    for linha in ex.map(um, tarefas):
        print(linha, flush=True)
