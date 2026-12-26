"""Responde todas as perguntas, sem cache, e guarda para correção. Uso: python resposta/medir.py ajuste

A correção é por leitura, contra o gabarito. Se parar no meio, continua de onde estava.
"""
import json
import sys
import time
from pathlib import Path

from perguntar import ia, responder

conjunto = sys.argv[1]
if conjunto == "teste":
    sys.exit("As perguntas do teste final só entram na etapa 6.")
saida = Path(f"resposta/respostas-{conjunto}{'-nuvem' if ia.online() else ''}.json")
prontas = json.loads(saida.read_text(encoding="utf-8")) if saida.exists() else {}
for n, q in enumerate(json.loads(Path(f"prova/{conjunto}.json").read_text(encoding="utf-8"))):
    if q["id"] in prontas:
        continue
    inicio = time.time()
    r = responder(conjunto, q["pergunta"])
    prontas[q["id"]] = {"tipo": q["tipo"], "pergunta": q["pergunta"], "certa": q["resposta"], "obrigatorio": q["obrigatorio"],
                        "caminho": r["rota"]["caminho"], "situacao": r.get("situacao"), "texto": r["texto"], "avisos": r["avisos"],
                        "paginas_lidas": [f"{t['arquivo']} p. {t['pagina']}" for t in r.get("trechos", [])],
                        "segundos": round(time.time() - inicio, 1), "lidos": r.get("lidos"), "escritos": r.get("escritos")}
    saida.write_text(json.dumps(prontas, ensure_ascii=False, indent=1), encoding="utf-8")
    if n % 8 == 7:  # o Ollama vai enchendo a memória; descarregar devolve
        ia.descarregar()
