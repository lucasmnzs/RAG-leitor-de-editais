"""Copia o índice sem nomes, CPF, matrícula nem e-mail de pessoas. Uso: python busca/publicar.py ajuste

A lista fica em .local/nomes.txt, um por linha, fora do repositório. Ela foi feita à mão, lendo os candidatos:
um edital novo precisa de uma lista nova.
"""
import re
import sqlite3
import sys
import unicodedata

from indexar import vetores

# CPF só de zeros é modelo a preencher; 11 algarismos depois de ":" é o CPF da assinatura digital
OUTROS = r"(?!000)\d{3}\.\d{3}\.\d{3}-\d{2}|(?<=:)\d{11}\b|\b(?:matricula(?: funcional)?|mat)\b(?: ?n[^ ]{0,2})?[: ]{1,3}\d[\d.-]{2,}"


def simples(t):
    """Sem acento e em minúsculas, com o mesmo número de letras, para as posições continuarem valendo."""
    return "".join(unicodedata.normalize("NFD", c)[0].lower() for c in t)


def tirar(texto, nomes):
    padrao = "|".join([r"\s+".join(map(re.escape, simples(n).split())) for n in nomes] + [OUTROS])
    for m in reversed(list(re.finditer(padrao, simples(texto)))):
        texto = texto[:m.start()] + "[dado pessoal]" + texto[m.end():]
    return texto


def lista():
    return [l.strip() for l in open(".local/nomes.txt", encoding="utf-8") if l.strip()]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    nomes = lista()
    origem = sqlite3.connect(f"file:dados/indice_{sys.argv[1]}.sqlite?mode=ro", uri=True)  # só leitura
    trechos = origem.execute("SELECT id, edital, arquivo, pagina, vale, texto, vetor FROM trechos").fetchall()
    con = sqlite3.connect(f"dados/publico_{sys.argv[1]}.sqlite")
    con.execute("DROP TABLE IF EXISTS trechos")
    con.execute("CREATE TABLE trechos (id INTEGER PRIMARY KEY, edital TEXT, arquivo TEXT, pagina INT, vale INT, texto TEXT, vetor BLOB)")
    con.executemany("INSERT INTO trechos VALUES (?,?,?,?,?,?,?)", trechos)
    mudou = [(tirar(t, nomes), n) for n, t in con.execute("SELECT id, texto FROM trechos").fetchall() if tirar(t, nomes) != t]
    for (texto, n), v in zip(mudou, vetores([t for t, _ in mudou])):
        con.execute("UPDATE trechos SET texto = ?, vetor = ? WHERE id = ?", (texto, v.tobytes(), n))
    con.commit()
    con.execute("VACUUM")  # apaga de verdade o texto antigo, que ficaria nas sobras do arquivo
    print(len(mudou), "trechos com dado pessoal retirado")
