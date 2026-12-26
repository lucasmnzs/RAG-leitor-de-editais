"""Confere o índice publicado. Uso: python busca/testar_publico.py ajuste (precisa da lista local e do Ollama ligado)"""
import json
import sqlite3
import sys

from buscar import NOMES, buscar
from publicar import lista, simples, tirar

exemplo = "assinado por Zé Tal:12345678901, Matrícula 5196-9, MAT:162, matrícula funcional nº 123, CPF 123.456.789-09, modelo 000.000.000-00, 12 meses"
assert tirar(exemplo, ["Ze Tal"]) == ("assinado por [dado pessoal]:[dado pessoal], [dado pessoal], [dado pessoal], [dado pessoal], CPF [dado pessoal], "
                                      "modelo 000.000.000-00, 12 meses")

conjunto, nomes = sys.argv[1], lista()
con = sqlite3.connect(f"file:dados/publico_{conjunto}.sqlite?mode=ro", uri=True)
textos = [t for (t,) in con.execute("SELECT texto FROM trechos")]
assert all(tirar(t, nomes) == t for t in textos)
arquivo = simples(open(f"dados/publico_{conjunto}.sqlite", "rb").read().decode("utf-8", "ignore"))
assert not [n for n in nomes if simples(n) in arquivo]  # nem nas sobras do arquivo

local = sqlite3.connect(f"file:dados/indice_{conjunto}.sqlite?mode=ro", uri=True)
casos = [(q["editais"][0], q["pergunta"]) for q in json.load(open(f"prova/{conjunto}.json", encoding="utf-8")) if len(q["editais"]) == 1]
iguais = sum(buscar(con, e, p) == buscar(local, e, p) for e, p in casos)
print(f"ok; a busca traz os mesmos 8 trechos em {iguais} de {len(casos)} perguntas")
