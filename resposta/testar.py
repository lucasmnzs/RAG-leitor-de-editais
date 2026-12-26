"""Testes da conferência e do cache, com um modelo de mentira. Uso: python resposta/testar.py"""
import json
import sqlite3

import perguntar as p

TRECHOS = [("e.pdf", 7, "O pagamento será feito em até 30 (trinta) dias. A multa será de 5% ao mês."), ("e.pdf", 9, "A garantia dura 03 (três) meses.")]
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE trechos (id INTEGER PRIMARY KEY, arquivo, pagina, texto)")
con.executemany("INSERT INTO trechos (arquivo, pagina, texto) VALUES (?,?,?)", TRECHOS)
p.buscar = lambda con, edital, pergunta: [1, 2]
digest, chamadas = "pesos-1", 0
p.ia.versao = lambda nome: digest


def modelo(*afirmacoes, encontrado=True, bruto=None, curta="Resposta."):
    def falso(pedido):
        global chamadas
        chamadas += 1
        return {"lidos": 0, "escritos": 0, "conteudo": bruto or json.dumps({"afirmacoes": [{"texto": t, "fonte": f} for t, f in afirmacoes], "resposta_curta": curta, "encontrado": encontrado})}
    return falso


def perguntar(falso, pergunta="Qual é o prazo?", cache=None):
    return p.pelo_texto(con, "ajuste", pergunta, "ancine", cache, falso)


# citação boa passa, com a página e a frase certas; número com zero à esquerda é o mesmo número
r = perguntar(modelo(("O pagamento sai em até 30 dias.", 1), ("A garantia é de 3 meses.", 2)))
assert r["situacao"] == "conferida" and r["afirmacoes"][0]["pagina"] == 7
assert r["afirmacoes"][0]["citacao"] == "O pagamento será feito em até 30 (trinta) dias."

# pergunta repetida, trecho que não existe, número trocado e número de outro trecho são barrados
for ruim in [("Qual é o prazo?", 1), ("O pagamento sai em até 30 dias.", 8), ("O pagamento sai em até 45 dias.", 1), ("A multa é de 5% ao mês.", 2)]:
    r = perguntar(modelo(ruim))
    assert r["situacao"] == "com problema" and r["afirmacoes"][0]["problema"], ruim

assert len(perguntar(modelo(("São 30 dias.", 1), ("São 30 dias.", 1)))["afirmacoes"]) == 1
assert perguntar(modelo(("São 30 dias.", 1), curta="São 45 dias."))["situacao"] == "com problema"  # a resposta curta também é conferida
assert perguntar(modelo(encontrado=False))["situacao"] == "não encontrei"
for quebrado in ('{"afirmacoes": [{"tex', '{"encontrado": true}', "Desculpe, não sei."):
    assert perguntar(modelo(bruto=quebrado))["situacao"] == "falhou"

# cache: igual reaproveita; mudou pergunta, texto, instrução ou modelo, responde de novo
cache, bom = sqlite3.connect(":memory:"), modelo(("O pagamento sai em até 30 dias.", 1))
chamadas = 0
assert not perguntar(bom, cache=cache)["do_cache"] and perguntar(bom, cache=cache)["do_cache"] and chamadas == 1
perguntar(bom, "Qual é o prazo mesmo?", cache)
con.execute("UPDATE trechos SET texto = 'O pagamento será feito em até 60 dias.' WHERE id = 1")
assert perguntar(bom, cache=cache)["situacao"] == "com problema"  # não serviu a resposta velha
p.INSTRUCAO += " "
perguntar(bom, cache=cache)
digest = "pesos-2"
perguntar(bom, cache=cache)
versao, p.csv.DictReader = p.csv.DictReader, lambda f: [{"id": "ancine", "sha256": "edital retificado"}]
perguntar(bom, cache=cache)
p.csv.DictReader = versao
assert chamadas == 6, chamadas
perguntar(modelo(bruto="{"), "Outra?", cache)
assert not perguntar(bom, "Outra?", cache)["do_cache"]  # resposta quebrada não fica guardada
assert p.sem_fonte("Não exige, conforme o trecho 3. Fonte: 3") == "Não exige."
assert p.sem_fonte("Preço global (trecho 1) e unitário (trechos 2 e 3).") == "Preço global e unitário."
assert p.sem_fonte("A fonte de recursos é o item 10.") == "A fonte de recursos é o item 10."
print("ok")
