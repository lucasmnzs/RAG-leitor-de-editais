"""Lê um PDF página por página e marca o que não foi lido."""
import re
from collections import Counter

import pymupdf


def ler_paginas(pdf):
    # Viamão separa palavras com um espaço invisível (U+200B). Sem a troca, "O início" vira uma palavra só.
    # "ﬁ" e "ﬂ" são letras únicas que juntam duas; U+F001 é o "fi" da Ancine.
    trocas = str.maketrans({"\u200b": " ", "ﬁ": "fi", "ﬂ": "fl", "\uf001": "fi"})
    return [p.get_text().translate(trocas) for p in pdf]


def imagens_com_conteudo(pdf, minimo=0.04):
    """Páginas com imagem de mais de 4% da área que não se repete no arquivo (logotipo se repete)."""
    vezes = Counter(i[0] for p in pdf for i in p.get_images())
    achadas = set()
    for p in pdf:
        for i in p.get_image_info(xrefs=True):
            area = abs(pymupdf.Rect(i["bbox"]) & p.rect) / abs(p.rect)
            if area > minimo and vezes[i["xref"]] <= 3:
                achadas.add(p.number + 1)
    return achadas


def ler(ident, arquivo, pdf):
    com_imagem = imagens_com_conteudo(pdf)
    return [{"edital": ident, "arquivo": arquivo, "pagina": k, "texto": texto,
             "lida": len(re.sub(r"\s", "", texto)) >= 100, "tem_imagem": k in com_imagem} for k, texto in enumerate(ler_paginas(pdf), 1)]
