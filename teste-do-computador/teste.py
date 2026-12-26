"""Teste rapido do modelo local com paginas reais do Edital 126/2026 do STF."""
import json
import re
import subprocess
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
PDF, MODELO, SAIDA = sys.argv[1], sys.argv[2], sys.argv[3]
API = "http://127.0.0.1:11434"

paginas = subprocess.run(
    ["pdftotext", "-q", "-layout", "-enc", "UTF-8", PDF, "-"], capture_output=True
).stdout.decode("utf-8").split("\f")


def pagina(n):
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", paginas[n - 1])).strip()


INSTRUCAO = (
    "Você responde perguntas sobre um edital usando apenas as páginas fornecidas. "
    "Responda em português, em no máximo quatro frases. No fim, cite a página assim: [página N]. "
    "Se houver mais de um caso, explique todos. "
    'Se a informação não estiver nas páginas, responda só: "Não encontrei no edital."'
)

# pergunta, paginas enviadas, o que uma resposta certa precisa trazer
CASOS = [
    ("Qual é o valor máximo admitido?", [1, 7, 12], "R$ 8.063.700,03, página 1"),
    ("Posso participar junto com outra empresa, em consórcio?", [40, 9, 10], "Não, página 40"),
    ("Qual é o percentual da garantia de execução do contrato?", [10, 8, 12], "5%, página 10"),
    ("Qual é a multa?", [12, 48, 10], "5%, 15%, 30% (p. 12) e fórmula (p. 48)"),
    ("Qual empresa venceu a licitação?", [1, 10, 13], "Não encontrei"),
]


def chamar(rota, corpo=None):
    dados = json.dumps(corpo).encode() if corpo else None
    req = urllib.request.Request(API + rota, dados, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=280))


def perguntar(pergunta, nums):
    contexto = "\n\n".join(f"=== PÁGINA {n} ===\n{pagina(n)}" for n in nums)
    return chamar("/api/chat", {
        "model": MODELO, "stream": False, "think": False, "keep_alive": "10m",
        "format": {"type": "object", "properties": {"encontrado": {"type": "boolean"}, "resposta": {"type": "string"},
                   "paginas": {"type": "array", "items": {"type": "integer"}}}, "required": ["encontrado", "resposta", "paginas"]},
        "options": {"temperature": 0, "seed": 7, "num_ctx": 8192, "num_predict": 400},
        "messages": [
            {"role": "system", "content": INSTRUCAO},
            {"role": "user", "content": f"{contexto}\n\nPERGUNTA: {pergunta}"},
        ],
    })


t = time.time()
chamar("/api/chat", {"model": MODELO, "stream": False, "think": False, "options": {"num_ctx": 8192, "num_predict": 1},
                     "messages": [{"role": "user", "content": "oi"}]})
print(f"carregar o modelo: {time.time() - t:.1f}s")
for m in chamar("/api/ps")["models"]:
    print(f"{m['name']}: {m['size'] / 1e9:.1f} GB no total, {m['size_vram'] / 1e9:.1f} GB na placa")

registros = []
def ram():
    import ctypes
    class M(ctypes.Structure):
        _fields_ = [("l", ctypes.c_ulong), ("c", ctypes.c_ulong)] + [(x, ctypes.c_ulonglong) for x in "abdefgh"]
    m = M(); m.l = ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.b / 2**30


for pergunta, nums, esperado in CASOS:
    print(f"RAM livre: {ram():.1f} GB")
    if ram() < 2:
        print("parei: pouca RAM"); break
    t = time.time()
    r = perguntar(pergunta, nums)
    seg = time.time() - t
    reg = {
        "pergunta": pergunta, "esperado": esperado, "resposta": r["message"]["content"].strip(),
        "segundos": round(seg, 1), "tokens_entrada": r["prompt_eval_count"], "tokens_saida": r["eval_count"],
        "leitura_tok_s": round(r["prompt_eval_count"] / (r["prompt_eval_duration"] / 1e9)),
        "escrita_tok_s": round(r["eval_count"] / (r["eval_duration"] / 1e9), 1),
        "fim": r.get("done_reason"),
    }
    registros.append(reg)
    print("\n" + json.dumps(reg, ensure_ascii=False, indent=1), flush=True)
with open(SAIDA, "w", encoding="utf-8") as f:
    json.dump(registros, f, ensure_ascii=False, indent=1)

chamar("/api/generate", {"model": MODELO, "keep_alive": 0})
