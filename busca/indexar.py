"""Corta os editais em trechos e guarda no índice. Uso: python busca/indexar.py ajuste [--sem-sentido]

Cada trecho fica dentro de uma página só, para a citação ter sempre uma página exata.
"""
import csv
import json
import re
import sqlite3
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parent.parent))
import ia

TAMANHO, SOBRA = 900, 200  # em letras; a sobra repete o fim de um trecho no começo do próximo


def limpar(paginas):
    """Tira o cabeçalho e o rodapé: linhas que se repetem em mais da metade das páginas do arquivo."""
    linhas = [[re.sub(r"\s+", " ", l).strip() for l in p["texto"].splitlines()] for p in paginas]
    chave = lambda l: re.sub(r"\d+", "#", l)
    vezes = Counter(c for ls in linhas for c in {chave(l) for l in ls if l})
    repete = {c for c, n in vezes.items() if len(paginas) >= 5 and n > len(paginas) / 2}
    return [" ".join(l for l in ls if l and chave(l) not in repete) for ls in linhas]


def cortar(texto):
    trechos, i = [], 0
    while i < len(texto):
        fim = min(i + TAMANHO, len(texto))
        if fim < len(texto):  # prefere parar no fim de uma frase; se não der, num espaço
            corte = max(texto.rfind(s, i + TAMANHO // 2, fim) for s in (". ", "; ", ": "))
            corte = corte + 1 if corte > 0 else texto.rfind(" ", i, fim)
            fim = corte if corte > i else fim
        trechos.append(texto[i:fim].strip())
        if fim == len(texto):
            break
        espaco = texto.find(" ", fim - SOBRA)
        i = espaco + 1 if i < espaco < fim else fim
    return [t for t in trechos if t]


def vetores(textos):
    """Transforma textos em listas de números (bge-m3). Textos parecidos ficam com números parecidos."""
    v = np.array(ia.vetores(textos), dtype=np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def main(conjunto, com_sentido=True):
    arquivos = [l for l in csv.DictReader(open("dados/editais.csv", encoding="utf-8")) if l["conjunto"] == conjunto]
    con = sqlite3.connect(f"dados/indice_{conjunto}.sqlite")
    try:  # reaproveita o que já foi calculado para o mesmo texto
        prontos = dict(con.execute("SELECT texto, vetor FROM trechos WHERE vetor IS NOT NULL"))
    except sqlite3.OperationalError:
        prontos = {}
    con.executescript("""
        DROP TABLE IF EXISTS trechos; DROP TABLE IF EXISTS palavras;
        CREATE TABLE trechos (id INTEGER PRIMARY KEY, edital TEXT, arquivo TEXT, pagina INT, vale INT, texto TEXT, vetor BLOB);
        CREATE VIRTUAL TABLE palavras USING fts5(texto, tokenize="unicode61 remove_diacritics 2", prefix='5 6');""")
    for a in arquivos:
        paginas = [json.loads(l) for l in open(f"dados/texto/{a['id']}.jsonl", encoding="utf-8")]
        paginas = [p for p in paginas if p["arquivo"] == a["arquivo"]]
        vale = a.get("vale", "sim") != "não"  # versão substituída entra no índice, mas a busca não a mostra
        for p, texto in zip(paginas, limpar(paginas)):
            for t in cortar(texto):
                n = con.execute("INSERT INTO trechos (edital, arquivo, pagina, vale, texto, vetor) VALUES (?,?,?,?,?,?)",
                                (a["id"], a["arquivo"], p["pagina"], vale, t, prontos.get(t))).lastrowid
                con.execute("INSERT INTO palavras (rowid, texto) VALUES (?,?)", (n, t))
    con.commit()
    linhas = con.execute("SELECT id, texto FROM trechos WHERE vetor IS NULL ORDER BY id").fetchall()
    total = con.execute("SELECT count(*) FROM trechos").fetchone()[0]
    print(total, "trechos;", len(linhas), "sem vetor")
    if com_sentido:
        inicio = time.time()
        for i in range(0, len(linhas), 32):
            lote = linhas[i:i + 32]
            for (n, _), v in zip(lote, vetores([t for _, t in lote])):
                con.execute("UPDATE trechos SET vetor = ? WHERE id = ?", (v.tobytes(), n))
            con.commit()
        print(f"vetores em {time.time() - inicio:.0f} s")
    con.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], "--sem-sentido" not in sys.argv)
