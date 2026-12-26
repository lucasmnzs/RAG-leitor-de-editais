"""Testes rápidos da busca. Uso: python busca/testar.py (precisa do Ollama ligado)"""
import sqlite3
from pathlib import Path

from buscar import FORMAS, PASTA, buscar, sem_nome
from indexar import cortar, limpar, vetores

# o corte não perde nenhuma palavra e respeita o tamanho
texto = " ".join(f"palavra{i}." if i % 9 == 0 else f"palavra{i}" for i in range(800))
pedacos = cortar(texto)
assert set(texto.split()) == {p for t in pedacos for p in t.split()} and max(map(len, pedacos)) <= 900
assert cortar("x" * 2000) and cortar("") == []

# cabeçalho repetido sai, mesmo com o número da página mudando; o resto fica
paginas = [{"texto": f"ÓRGÃO TAL - página {i}\nconteúdo {'abcdef'[i]}"} for i in range(6)]
assert limpar(paginas) == [f"conteúdo {c}" for c in "abcdef"]

assert sem_nome("ancine", "Posso participar em consórcio na Ancine?") == "Posso participar em consórcio?"

# a busca nunca mostra versão substituída nem outro edital, em nenhuma das quatro formas
con = sqlite3.connect(":memory:")
con.executescript("""CREATE TABLE trechos (id INTEGER PRIMARY KEY, edital TEXT, arquivo TEXT, pagina INT, vale INT, texto TEXT, vetor BLOB);
                     CREATE VIRTUAL TABLE palavras USING fts5(texto, tokenize="unicode61 remove_diacritics 2");""")
casos = [("a", 1, "O prazo da garantia é de 12 meses."), ("a", 0, "O prazo da garantia é de 6 meses."),
         ("b", 1, "O prazo da garantia é de 3 meses."), ("a", 1, "O pregão será eletrônico.")]
for n, ((edital, vale, t), v) in enumerate(zip(casos, vetores([c[2] for c in casos])), 1):
    con.execute("INSERT INTO trechos VALUES (?,?,'x.pdf',1,?,?,?)", (n, edital, vale, t, v.tobytes()))
    con.execute("INSERT INTO palavras (rowid, texto) VALUES (?,?)", (n, t))
for forma in FORMAS:
    if forma == "reordenada" and not Path(PASTA).exists():  # o programa não usa essa forma; o modelo dela é opcional
        print("reordenada: não testada, falta o modelo em", PASTA)
        continue
    achados = buscar(con, "a", "Qual é o prazo da garantia?", forma, 10)
    assert achados[0] == 1 and set(achados) <= {1, 4}, (forma, achados)
    assert buscar(con, "nao-existe", "Qual é o prazo da garantia?", forma) == [], forma
print("ok")
