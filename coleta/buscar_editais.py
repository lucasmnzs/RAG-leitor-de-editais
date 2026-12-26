"""Passo 1: procura editais por frase exata e guarda os que passam no filtro."""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pncp import buscar

sys.stdout.reconfigure(encoding="utf-8")
FRASES = [
    "tecnologia da informação", "ciência de dados", "análise de dados", "engenharia de dados",
    "governança de dados", "business intelligence", "inteligência artificial", "power bi",
    "desenvolvimento de software", "fábrica de software", "computação em nuvem",
    "segurança da informação", "suporte técnico de TI", "service desk", "consultoria especializada",
    "transformação digital", "proteção de dados", "solução de software", "central de serviços", "data center",
]
SIM = re.compile(r"tecnologia da informa|\bTIC?\b|dados|software|sistema|inteligência artificial|business intelligence|"
                 r"power bi|nuvem|segurança da informa|service desk|consultoria|transformação digital|data ?center", re.I)
NAO = re.compile(r"energia|elétric|eletric|combust|medicament|veícul|veicul|hospitalar|laborat|obra|engenharia civil|"
                 r"aliment|limpeza|ar.condicionado|fotovolt|mobili|curso|leilão", re.I)
MODALIDADES = ("Pregão - Eletrônico", "Concorrência - Eletrônica", "Pregão", "Concorrência")
SAIDA = Path(".local/candidatos.json")


def uma(par):
    try:
        return buscar(*par).get("items", [])
    except Exception as e:  # uma frase que falha não derruba as outras
        print("falhou:", par, e)
        return []


pares = [(f, s, p) for f in FRASES for s in ("recebendo_proposta", "encerradas") for p in (1, 2)]
with ThreadPoolExecutor(2) as ex:
    itens = [i for lote in ex.map(uma, pares) for i in lote]
unicos = {i["numero_controle_pncp"]: i for i in itens}
bons = [i for i in unicos.values()
        if i["modalidade_licitacao_nome"].startswith(MODALIDADES)
        and SIM.search(i["description"] or "") and not NAO.search((i["description"] or "") + i["orgao_nome"])]
SAIDA.write_text(json.dumps(bons, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "resultados;", len(unicos), "únicos;", len(bons), "no filtro")
