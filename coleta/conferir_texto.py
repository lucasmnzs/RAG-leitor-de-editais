"""Passo 4: confere cada PDF por página. Uma linha por arquivo e o detalhe em .local/conferencia.json

quase vazia = menos de 100 caracteres copiáveis
suspeita    = tem texto, mas poucas palavras comuns do português (letra trocada, tabela ou fórmula)
tabela      = página com linhas de grade desenhadas (estimativa)
"""
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pymupdf

COMUNS = set("de da do das dos a o as os e em no na nos nas para por com que ou ao à se não ser será um uma".split())


def grade(pagina):
    """Página tem grade de tabela? Conta as posições das linhas desenhadas: 4 horizontais e 3 verticais.

    É uma estimativa para triagem. O page.find_tables() do PyMuPDF derrubou o processo nestes arquivos.
    """
    ys, xs = set(), set()
    for d in pagina.get_cdrawings():
        for item in d["items"]:
            if item[0] == "re":
                x0, y0, x1, y1 = item[1][:4]
            elif item[0] == "l":
                (x0, y0), (x1, y1) = item[1], item[2]
            else:
                continue
            if abs(x1 - x0) > 20:
                ys |= {round(y0 / 4), round(y1 / 4)}
            if abs(y1 - y0) > 8:
                xs |= {round(x0 / 4), round(x1 / 4)}
    return len(ys) >= 4 and len(xs) >= 3


def um(caminho):
    r = {"arquivo": caminho, "vazias": [], "suspeitas": [], "tabelas": [], "chars": 0}
    try:
        doc = pymupdf.open(caminho)
        r["paginas"] = len(doc)
        for k, p in enumerate(doc, 1):
            t = p.get_text()
            n = len(re.sub(r"\s", "", t))
            r["chars"] += n
            if n < 100:
                r["vazias"].append(k)
                continue
            palavras = re.findall(r"[a-zà-ú]+", t.lower())
            if t.count("\ufffd") > 5 or sum(w in COMUNS for w in palavras) < 0.12 * len(palavras):
                r["suspeitas"].append(k)
            if grade(p):
                r["tabelas"].append(k)
    except Exception as e:
        r["erro"] = str(e)
    return r


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    # Só os documentos que formam cada edital (coleta/selecao.json); anexos de preço e modelos ficam de fora.
    escolha = json.loads(Path("coleta/selecao.json").read_text(encoding="utf-8"))
    pdfs = [str(c) for n, padroes in escolha.items() for g in padroes for c in Path("dados/pdf").glob(f"{int(n):03d}_*/{g}")]
    with ProcessPoolExecutor(4) as ex:
        linhas = sorted(ex.map(um, pdfs), key=lambda r: r["arquivo"])
    Path(".local/conferencia.json").write_text(json.dumps(linhas, ensure_ascii=False, indent=1), encoding="utf-8")
    pasta = ""
    for r in linhas:
        c = Path(r["arquivo"])
        if c.parent.name != pasta:
            pasta = c.parent.name
            print("\n##", pasta)
        if "erro" in r:
            print("  ERRO", c.name, r["erro"])
        else:
            print(f"  {c.name[:58]:58} pág {r['paginas']:4} | vazias {len(r['vazias']):3} | suspeitas {len(r['suspeitas']):3} | com tabela {len(r['tabelas']):3} | car/pág {r['chars'] // max(r['paginas'], 1)}")
