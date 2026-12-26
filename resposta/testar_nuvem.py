"""Testa a versão online com uma Cloudflare falsa, neste computador. Uso: python resposta/testar_nuvem.py

Precisa do Python que tem o Streamlit. Não mede a qualidade da IA nem prova que a Cloudflare de verdade aceita o pedido.
"""
import json
import os
import sqlite3
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import numpy as np

os.environ |= {"CLOUDFLARE_ACCOUNT_ID": "conta", "CLOUDFLARE_API_TOKEN": "chave-falsa"}
import perguntar as p

con = sqlite3.connect("file:dados/publico_ajuste.sqlite?mode=ro", uri=True)
vetor = np.frombuffer(con.execute("SELECT vetor FROM trechos WHERE edital = 'ancine'").fetchone()[0], np.float32).tolist()
certo = json.dumps({"afirmacoes": [{"texto": "A regra está neste trecho do edital.", "fonte": 1}],
                    "resposta_curta": "Sim. A regra está escrita neste trecho do edital.", "encontrado": True})
modo, vistos = "certo", []


class Falsa(BaseHTTPRequestHandler):
    def do_POST(self):
        corpo = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        vistos.append((self.path, self.headers["Authorization"], corpo))
        if modo == "limite":
            self.send_response(429)
            self.end_headers()
            return
        texto = {"certo": f"```json\n{certo}\n```", "torto": "Desculpe, não sei."}[modo]
        r = ({"result": {"data": [vetor for _ in corpo["text"]]}} if "bge-m3" in self.path else
             {"choices": [{"message": {"content": texto}}], "usage": {"prompt_tokens": 9, "completion_tokens": 5}})
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(r).encode())

    def log_message(self, *a):
        pass


servidor = HTTPServer(("127.0.0.1", 0), Falsa)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
p.ia.NUVEM = f"http://127.0.0.1:{servidor.server_port}"
p.ia.LOCAL = "http://127.0.0.1:1"  # se alguém chamar o Ollama, falha

r = p.responder("ajuste", "Posso subcontratar?", None, "ancine")
assert r["situacao"] == "conferida" and r["afirmacoes"][0]["citacao"]
assert [c for c, *_ in vistos] == ["/client/v4/accounts/conta/ai/run/@cf/baai/bge-m3", "/client/v4/accounts/conta/ai/v1/chat/completions"]
assert all(a == "Bearer chave-falsa" for _, a, _ in vistos) and "afirmacoes" in vistos[1][2]["messages"][0]["content"]
modo = "torto"
assert p.responder("ajuste", "Posso subcontratar?", None, "ancine")["situacao"] == "falhou"

# a tela: pergunta de tabela não usa IA; no limite do dia, aparece o aviso e a tela continua de pé
from streamlit.testing.v1 import AppTest

modo = "limite"
vistos.clear()
tela = AppTest.from_file(str(Path("app.py").resolve()), default_timeout=30).run()
assert not tela.exception, tela.exception
next(b for b in tela.button if b.label.startswith("Qual dos editais tem o maior")).click()
tela.run()
assert not tela.exception and not vistos
tela.chat_input[0].set_value("Pergunta livre que ninguém fez antes?").run()
assert not tela.exception and "limite" in tela.error[0].value and vistos
assert all("chave-falsa" not in str(e.value) for e in tela.error)
print("ok")
