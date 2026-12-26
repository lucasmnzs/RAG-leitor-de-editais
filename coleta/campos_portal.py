"""Baixa os campos que o PNCP entrega organizados. Uso: campos_portal.py ajuste

Grava dados/portal_<conjunto>.csv. Os do teste final só serão baixados quando forem necessários.
"""
import csv
import sys
import time
from datetime import date

from pncp import BASE, ler_json

conjunto = sys.argv[1]
links = {l["id"]: l["link_pncp"] for l in csv.DictReader(open("dados/editais.csv", encoding="utf-8")) if l["conjunto"] == conjunto}
linhas = []
for ident, link in links.items():
    cnpj, ano, seq = link.split("/")[-3:]
    c = ler_json(f"{BASE}/api/consulta/v1/orgaos/{cnpj}/compras/{ano}/{seq}")
    linhas.append({
        "id": ident, "orgao": c["orgaoEntidade"]["razaoSocial"], "unidade": c["unidadeOrgao"]["nomeUnidade"],
        "uf": c["unidadeOrgao"]["ufSigla"], "municipio": c["unidadeOrgao"]["municipioNome"],
        "modalidade": c["modalidadeNome"], "abertura_propostas": c["dataAberturaProposta"],
        "encerramento_propostas": c["dataEncerramentoProposta"], "valor_estimado": c["valorTotalEstimado"],
        "orcamento_sigiloso": c.get("orcamentoSigilosoDescricao"), "situacao": c["situacaoCompraNome"],
        "link_pncp": link, "data_acesso": date.today().isoformat(),
    })
    time.sleep(1.2)
with open(f"dados/portal_{conjunto}.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, linhas[0].keys())
    w.writeheader()
    w.writerows(linhas)
