"""Responde pela tabela do portal, sem IA. Uso: python tabela/tabela.py ajuste "Qual é o valor estimado da Ancine?" """
import csv
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

from rota import NOMES, rotear, simples

ROTULOS = {"valor_estimado": "valor estimado", "orcamento_sigiloso": "sigilo do orçamento", "modalidade": "modalidade",
           "abertura_propostas": "início do recebimento de propostas", "encerramento_propostas": "fim do recebimento de propostas",
           "uf": "estado", "municipio": "município"}
REGIOES = {"nordeste": "AL BA CE MA PB PE PI RN SE", "sudeste": "ES MG RJ SP", "sul": "PR RS SC",
           "norte": "AC AM AP PA RO RR TO", "centro-oeste": "DF GO MS MT"}
ESTADOS = dict(par.split(":") for par in """acre:AC,alagoas:AL,amapa:AP,amazonas:AM,bahia:BA,ceara:CE,distrito federal:DF,espirito santo:ES,goias:GO,maranhao:MA,mato grosso do sul:MS,mato grosso:MT,minas gerais:MG,paraiba:PB,parana:PR,para:PA,pernambuco:PE,piaui:PI,rio de janeiro:RJ,rio grande do norte:RN,rio grande do sul:RS,rondonia:RO,roraima:RR,santa catarina:SC,sao paulo:SP,sergipe:SE,tocantins:TO""".split(","))


def abrir(conjunto):
    """Os CSV são a fonte; o banco é montado na memória, então nunca fica desatualizado."""
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    for tabela in ("portal", "conferidos", "nao_lidas"):
        carregar(con, tabela, list(csv.DictReader(open(f"dados/{tabela}_{conjunto}.csv", encoding="utf-8"))))
    return con


def carregar(con, tabela, linhas):
    con.execute(f"CREATE TABLE {tabela} ({', '.join(linhas[0])})")
    con.executemany(f"INSERT INTO {tabela} VALUES ({','.join('?' * len(linhas[0]))})", [list(l.values()) for l in linhas])


def sigiloso(linha):
    s = simples(linha["orcamento_sigiloso"] or "")
    return "sigilos" in s and "sem sigilo" not in s


def reais(v):
    return "R$ " + f"{float(v):,.2f}".translate(str.maketrans(",.", ".,"))


def mostrar(campo, valor):
    if campo == "valor_estimado":
        return reais(valor) if re.fullmatch(r"[\d.]+", valor) else valor
    if campo in ("abertura_propostas", "encerramento_propostas"):
        d = datetime.fromisoformat(valor)
        return d.strftime("%d/%m/%Y") + (d.strftime(" às %Hh%M") if "T" in valor else " (sem horário)")
    return valor


def valor_do_portal(linha, campo):
    if campo == "valor_estimado":
        if sigiloso(linha):
            return "sigiloso"
        if not float(linha[campo] or 0):
            return "não informado (o portal mostra zero)"
    if campo == "orcamento_sigiloso":
        return "sigiloso" if sigiloso(linha) else "não é sigiloso"
    return mostrar(campo, linha[campo]) if linha[campo] else "não informado"


def iguais(campo, portal, pdf):
    if campo == "valor_estimado":
        try:
            return abs(float(portal) - float(pdf)) < 0.005
        except ValueError:
            return False  # um lado tem número e o outro diz, por exemplo, "não divulgado"
    if campo in ("abertura_propostas", "encerramento_propostas"):
        return portal.startswith(pdf)  # o PDF pode trazer só o dia
    return re.sub(r"\W", "", simples(portal)) == re.sub(r"\W", "", simples(pdf))


def avisos(con, ids, campo):
    saida = []
    for i in ids:
        portal = con.execute("SELECT * FROM portal WHERE id = ?", (i,)).fetchone()
        campo_pdf = "orcamento_sigiloso" if campo == "valor_estimado" and sigiloso(portal) else campo
        do_pdf = con.execute("SELECT * FROM conferidos WHERE id = ? AND campo = ?", (i, campo_pdf)).fetchall()
        nome = NOMES.get(i, i)
        for l in do_pdf:
            if not iguais(campo_pdf, portal[campo_pdf] or "", l["valor_pdf"]):
                saida.append(f"DIVERGÊNCIA em {nome}, {ROTULOS[campo_pdf]}: o portal diz {mostrar(campo_pdf, portal[campo_pdf])}; "
                             f"o PDF diz {mostrar(campo_pdf, l['valor_pdf'])} ({l['arquivo']}, p. {l['pagina']}). Confirme com o órgão.")
        if not do_pdf:
            saida.append(f"{nome}: {ROTULOS[campo_pdf]} veio só do portal; não há registro conferido no PDF.")
        for l in con.execute("SELECT * FROM nao_lidas WHERE id = ?", (i,)):
            saida.append(f"{nome}: o programa não leu {l['arquivo']}, p. {l['pagina']}, que é uma imagem e pode mudar o edital.")
    return saida


def filtro(campo, p):
    """Que valor a pergunta procura quando pede uma lista: região, estado, modalidade ou sigilo."""
    if campo == "uf":
        for nome, siglas in REGIOES.items():
            if re.search(rf"\b{nome}\b", p) and not re.search(r"rio grande do|mato grosso do", p):
                return lambda l: l["uf"] in siglas.split()
        for nome, sigla in ESTADOS.items():
            if re.search(rf"\b{nome}\b", p.replace("para ", " ")):
                return lambda l: l["uf"] == sigla
    if campo == "modalidade":
        for nome in ("pregao", "pregoes", "concorrencia", "dispensa"):
            if re.search(rf"\b{nome}", p.replace("modalidade", "")):
                return lambda l: simples(l["modalidade"]).startswith(nome[:5])
    if campo == "orcamento_sigiloso":
        aberto = re.search(r"\b(nao|sem)\b.*sigil|divulg|public|abert|revel|inform", p) and not re.search(r"nao (divulg|public|abr|revel|inform)", p)
        return (lambda l: not sigiloso(l)) if aberto else sigiloso


def responder(con, pergunta, rota):
    campo, op, ids = rota["campo"], rota["operacao"], rota["editais"]
    linhas = [dict(l) for l in con.execute(f"SELECT * FROM portal WHERE id IN ({','.join('?' * len(ids))}) ORDER BY rowid", ids)]
    nome = lambda l: NOMES.get(l["id"], l["id"])
    com_valor = [l for l in linhas if campo != "valor_estimado" or (not sigiloso(l) and float(l[campo] or 0))]
    fora = [nome(l) for l in linhas if l not in com_valor]
    nota = f" Ficaram fora da conta, por não terem valor divulgado: {', '.join(fora)}." if fora else ""

    if op == "ver":
        texto = f"{nome(linhas[0])}, {ROTULOS[campo]}: {valor_do_portal(linhas[0], campo)}."
    elif op == "soma" and campo == "valor_estimado":
        texto = f"A soma é {reais(sum(float(l[campo]) for l in com_valor))}, de {len(com_valor)} editais." + nota
    elif op in ("maior", "menor") and com_valor and campo in ("valor_estimado", "abertura_propostas", "encerramento_propostas"):
        chave = (lambda l: float(l[campo])) if campo == "valor_estimado" else (lambda l: l[campo])
        alvo = (max if op == "maior" else min)(map(chave, com_valor))
        texto = "; ".join(f"{nome(l)}: {valor_do_portal(l, campo)}" for l in com_valor if chave(l) == alvo) + "." + nota
    elif serve := filtro(campo, simples(pergunta)):
        certos = [l for l in linhas if serve(l)]
        texto = f"{len(certos)} de {len(linhas)}: " + (", ".join(f"{nome(l)} ({valor_do_portal(l, campo)})" for l in certos) or "nenhum") + "."
    else:
        if "propostas" in campo:
            linhas.sort(key=lambda l: l[campo])
        texto = "; ".join(f"{nome(l)}: {valor_do_portal(l, campo)}" for l in linhas) + "."
    return {"texto": texto, "avisos": avisos(con, ids, campo), "links": [l["link_pncp"] for l in linhas]}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    rota = rotear(sys.argv[2])
    print(f"Caminho: {rota['caminho']} ({rota['motivo']})")
    if rota["caminho"] == "tabela":
        r = responder(abrir(sys.argv[1]), sys.argv[2], rota)
        print(r["texto"], *("! " + a for a in r["avisos"]), "Fonte: " + " ".join(r["links"]), sep="\n")
