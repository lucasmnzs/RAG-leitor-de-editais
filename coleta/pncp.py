"""Acesso ao PNCP com nova tentativa. Só usa a biblioteca padrão do Python."""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://pncp.gov.br"


def baixar(url, tentativas=5, limite=60_000_000):
    """Devolve (bytes, cabeçalhos). Espera mais a cada falha: 2, 4, 8, 16 segundos."""
    for n in range(tentativas):
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(pedido, timeout=60) as r:
                dados = r.read(limite + 1)
                if len(dados) > limite:
                    raise ValueError(f"arquivo maior que o limite: {url}")
                return dados, r.headers
        except urllib.error.HTTPError as e:
            if e.code in (400, 404, 422) or n == tentativas - 1:
                raise
            if e.code == 429:  # o portal pediu para ir mais devagar
                espera = e.headers.get("Retry-After") or ""
                time.sleep(min(int(espera), 30) if espera.isdigit() else 5)
        except (OSError, TimeoutError):
            if n == tentativas - 1:
                raise
        time.sleep(2 ** (n + 1))


def ler_json(url):
    return json.loads(baixar(url)[0])


def buscar(frase, status, pagina=1, tamanho=50):
    """Mesma busca da tela do portal. Entre aspas, procura a frase exata."""
    q = urllib.parse.urlencode({
        "q": f'"{frase}"', "tipos_documento": "edital", "ordenacao": "-data",
        "pagina": pagina, "tam_pagina": tamanho, "status": status,
    })
    return ler_json(f"{BASE}/api/search/?{q}")


def arquivos(cnpj, ano, sequencial):
    return ler_json(f"{BASE}/api/pncp/v1/orgaos/{cnpj}/compras/{ano}/{sequencial}/arquivos")
