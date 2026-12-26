"""Procura palavras em que "ti" virou outra letra ou sumiu, como "par*cipação", "garanDa" e "es mado".

Uma palavra conta como estragada se não existe nos outros editais, mas passa a existir quando o "ti" volta.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
textos = {}
for n, padroes in json.loads(Path("coleta/selecao.json").read_text(encoding="utf-8")).items():
    (pasta,) = Path("dados/pdf").glob(f"{int(n):03d}_*")
    t = " ".join(p.get_text() for g in padroes for f in pasta.glob(g) for p in pymupdf.open(f)).lower()
    textos[pasta.name[:30]] = re.sub("\u200b", " ", t).replace("ﬁ", "fi").replace("ﬂ", "fl")
palavras = {k: re.findall(r"[^\W\d_]+(?:\*+[^\W\d_]+)*", t) for k, t in textos.items()}
em_quantos = Counter(w for lista in palavras.values() for w in set(lista))
conhecidas = {w for w, q in em_quantos.items() if q >= 3}


def original(w):
    if w in conhecidas or len(w) < 5:
        return None
    return next((c for i in range(1, len(w)) if w[i] != "t"
                 for c in [w[:i] + "ti" + w[i + 1:]] if c in conhecidas), None)


for k, lista in palavras.items():
    ruins = Counter(f"{w}={o}" for w in lista if (o := original(w)))
    ruins.update(f"{a} {b}={a}ti{b}" for a, b in zip(lista, lista[1:])
                 if len(a + b) > 4 and a + "ti" + b in conhecidas and not (a in conhecidas and b in conhecidas))
    print(f"{k:32} {sum(ruins.values()):4} em {len(lista):6} palavras | {[x for x, _ in ruins.most_common(6)]}")
