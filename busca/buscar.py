"""As quatro formas de buscar. Uso: python busca/buscar.py ajuste ancine "Posso subcontratar?" """
import re
import sqlite3
import sys
import unicodedata
from functools import cache
from pathlib import Path

import numpy as np

from indexar import vetores

sys.path.append(str(Path(__file__).parent.parent / "tabela"))
from rota import NOMES

PASTA = "modelos/bge-reranker-v2-m3-int8/"
FORMAS = ("palavras", "sentido", "juntas", "reordenada")
CANDIDATOS = 20  # quantos trechos o reordenador lê
VAZIAS = set("""a o as os um uma de do da dos das em no na nos nas e ou que se por para com sem ao aos pelo pela qual quais
quanto quantos quanta quantas quando como onde quem e ser sao tem ter tenho preciso precisa posso pode devo eu meu minha
esse essa este esta isso mais edital licitacao""".split())


def sem_nome(edital, pergunta):
    """O filtro já escolheu o edital. O nome do órgão só puxaria as páginas que mais o repetem."""
    nome = NOMES.get(edital)
    return re.sub(rf"\s*\b((d|n)?[aeo]s?|para( [ao])?|pel[ao]|em)?\s*\b{nome}\b", "", pergunta, flags=re.I) if nome else pergunta


def termos(pergunta):
    t = unicodedata.normalize("NFD", pergunta.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return list(dict.fromkeys(p for p in re.findall(r"[a-z0-9]+", t) if p not in VAZIAS))


def por_palavras(con, edital, pergunta, k):
    # as 6 primeiras letras bastam: "garantias" acha "garantia", "prorrogar" acha "prorrogado"
    consulta = " OR ".join(f'"{t[:6]}"*' if len(t) >= 6 else f'"{t}"' for t in termos(pergunta))
    if not consulta:
        return []
    return [l[0] for l in con.execute(
        """SELECT t.id FROM palavras JOIN trechos t ON t.id = palavras.rowid
           WHERE palavras MATCH ? AND t.edital = ? AND t.vale = 1 ORDER BY bm25(palavras), t.id LIMIT ?""",
        (consulta, edital, k))]


def por_sentido(con, edital, pergunta, k):
    linhas = con.execute("SELECT id, vetor FROM trechos WHERE edital = ? AND vale = 1", (edital,)).fetchall()
    if not linhas:
        return []
    notas = np.stack([np.frombuffer(v, dtype=np.float32) for _, v in linhas]) @ vetores([pergunta])[0]
    return [linhas[i][0] for i in np.argsort(-notas)[:k]]


def juntar(*listas):
    """Soma 1/(60 + posição) de cada lista: quem vai bem nas duas sobe."""
    notas = {}
    for lista in listas:
        for pos, n in enumerate(lista, 1):
            notas[n] = notas.get(n, 0) + 1 / (60 + pos)
    return sorted(notas, key=notas.get, reverse=True)


@cache
def reordenador():
    import onnxruntime
    from tokenizers import Tokenizer
    return Tokenizer.from_file(PASTA + "tokenizer.json").compile(), onnxruntime.InferenceSession(PASTA + "model_int8.onnx", providers=["CPUExecutionProvider"])


def reordenar(con, pergunta, ids):
    from tokenizers import Padding, Truncation
    tok, modelo = reordenador()
    textos = dict(con.execute(f"SELECT id, texto FROM trechos WHERE id IN ({','.join('?' * len(ids))})", ids))
    pares = tok.encode_batch([(pergunta, textos[n]) for n in ids],
                             truncation=Truncation(512), padding=Padding(pad_id=1, pad_token="<pad>"))
    notas = modelo.run(None, {"input_ids": np.array([p.ids for p in pares], dtype=np.int64),
                              "attention_mask": np.array([p.attention_mask for p in pares], dtype=np.int64)})[0][:, 0]
    return [ids[i] for i in np.argsort(-notas)]


def buscar(con, edital, pergunta, forma="sentido", k=8):
    pergunta = sem_nome(edital, pergunta)
    if forma == "palavras":
        return por_palavras(con, edital, pergunta, k)
    if forma == "sentido":
        return por_sentido(con, edital, pergunta, k)
    ids = juntar(por_palavras(con, edital, pergunta, 50), por_sentido(con, edital, pergunta, 50))
    if forma == "reordenada" and ids:
        ids = reordenar(con, pergunta, ids[:CANDIDATOS])
    return ids[:k]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    con = sqlite3.connect(f"dados/indice_{sys.argv[1]}.sqlite")
    for n in buscar(con, sys.argv[2], sys.argv[3]):
        arquivo, pagina, texto = con.execute("SELECT arquivo, pagina, texto FROM trechos WHERE id = ?", (n,)).fetchone()
        print(f"[{arquivo}, p. {pagina}] {texto[:300]}\n")
