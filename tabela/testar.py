"""Testes da tabela, do aviso de divergência e do roteamento. Uso: python tabela/testar.py"""
import json
import re
import sqlite3

from rota import rotear
from tabela import abrir, avisos, carregar, iguais, responder

junto = lambda t: re.sub(r"\s+", "", t).lower()

# cada valor "conferido no PDF" tem de estar na página citada
con = abrir("ajuste")
for l in con.execute("SELECT * FROM conferidos"):
    paginas = map(json.loads, open(f"dados/texto/{l['id']}.jsonl", encoding="utf-8"))
    texto = next(p["texto"] for p in paginas if (p["arquivo"], p["pagina"]) == (l["arquivo"], int(l["pagina"])))
    assert junto(l["trecho"]) in junto(texto), tuple(l)


# a lista de páginas não lidas bate com a leitura dos PDF
faltam = {(p["edital"], p["arquivo"], p["pagina"]) for (i,) in con.execute("SELECT id FROM portal")
          for p in map(json.loads, open(f"dados/texto/{i}.jsonl", encoding="utf-8")) if not p["lida"]}
assert {(l["id"], l["arquivo"], int(l["pagina"])) for l in con.execute("SELECT * FROM nao_lidas")} == faltam


def um(valor, sigilo, campo="valor_estimado", pdf=None):
    """Monta um edital só, com o que o portal e o PDF dizem, e devolve a resposta do valor."""
    c = sqlite3.connect(":memory:")
    c.row_factory = sqlite3.Row
    carregar(c, "portal", [{"id": "x", "valor_estimado": valor, "orcamento_sigiloso": sigilo, "link_pncp": "link"}])
    carregar(c, "conferidos", [{"id": "x", "campo": campo, "valor_pdf": pdf, "arquivo": "e.pdf", "pagina": "1", "trecho": ""}])
    c.execute("CREATE TABLE nao_lidas (id, arquivo, pagina)")
    return responder(c, "", {"campo": "valor_estimado", "operacao": "ver", "editais": ["x"]})


# caso real da Enap, que ficou na reserva: portal e PDF divergem, e os dois valores aparecem
r = um("841285.34", "Compra sem sigilo", pdf="10095424.38")
assert len(r["avisos"]) == 1 and "841.285,34" in r["avisos"][0] and "10.095.424,38" in r["avisos"][0]
assert um("841285.34", "Compra sem sigilo", pdf="841285.34")["avisos"] == []  # iguais: sem alarme falso
assert "não divulgado" in um("500.0", "Compra sem sigilo", pdf="não divulgado")["avisos"][0]  # inventado

# zero nunca vira preço
assert "sigiloso" in um("0.0", "Compra totalmente sigilosa", "orcamento_sigiloso", "Compra totalmente sigilosa")["texto"]
assert "não informado" in um("0.0", "Compra sem sigilo", pdf="10")["texto"]

assert iguais("encerramento_propostas", "2027-01-05T08:01:00", "2027-01-05")
assert not iguais("encerramento_propostas", "2025-11-04T14:00:00", "2025-11-04T13:45")
assert iguais("modalidade", "Pregão - Eletrônico", "Pregão eletrônico")
assert any("13h45" in a for a in avisos(con, ["sefaz-ba"], "encerramento_propostas"))
assert any("imagem" in a for a in avisos(con, ["serra-do-mel"], "uf"))

assert rotear("Qual é o valor estimado?")["caminho"] == "perguntar"
assert rotear("Qual é o valor da multa da Ancine?")["caminho"] == "rag"
print("ok")
