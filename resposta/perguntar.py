"""Responde uma pergunta. Uso: python resposta/perguntar.py ajuste "Posso subcontratar na Ancine?" """
import csv
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).parent.parent
sys.path[:0] = [str(RAIZ), str(RAIZ / "busca"), str(RAIZ / "tabela")]
import ia
from buscar import buscar, termos
from rota import NOMES, rotear
from tabela import abrir
from tabela import responder as pela_tabela

OPCOES = {"temperature": 0, "seed": 7, "num_ctx": 8192, "num_predict": 800}
INSTRUCAO = """Você responde perguntas sobre um edital de licitação usando só os trechos numerados que recebe.
Regras:
- Escreva em português simples e responda direto ao que foi perguntado.
- Divida a resposta em afirmações curtas, sem repetir. Cada afirmação usa um trecho só, e "fonte" é o número dele.
- Se a regra muda conforme o caso (licitação ou contrato, tipo de empresa, gravidade), explique todos os casos.
- Se dois trechos se contradizem, traga os dois e diga que há contradição.
- Escreva com as suas palavras. Não copie trechos longos e nunca repita a pergunta.
- Em "resposta_curta", responda em uma ou duas frases diretas, juntando as afirmações. Se a pergunta for de sim ou não, comece com "Sim", "Não" ou "Depende" e diga em seguida a regra ou a condição principal. Se houver contradição, diga. Não escreva número de trecho nem "fonte" nela.
- Não use o que você sabe de fora e não deduza. Se os trechos não respondem à pergunta, deixe "afirmacoes" vazia e use "encontrado": false."""


def montar(pergunta, edital, trechos):
    """O pedido inteiro ao modelo. Também é a chave do cache: mudou qualquer parte, a resposta é refeita."""
    texto = "\n\n".join(f"[TRECHO {n}] ({t['arquivo']}, página {t['pagina']})\n{t['texto']}" for n, t in enumerate(trechos, 1))
    afirmacao = {"type": "object", "required": ["texto", "fonte"], "properties": {
        "texto": {"type": "string", "maxLength": 220}, "fonte": {"type": "integer", "enum": list(range(1, len(trechos) + 1))}}}
    # "encontrado" vem por último: no começo, o modelo decide antes de ler e quase sempre diz que não
    return {"model": ia.modelo(), "stream": False, "think": False, "keep_alive": "2m", "options": OPCOES,
            "format": {"type": "object", "required": ["afirmacoes", "resposta_curta", "encontrado"], "properties": {
                "afirmacoes": {"type": "array", "maxItems": 4, "items": afirmacao},
                "resposta_curta": {"type": "string", "minLength": 30, "maxLength": 350}, "encontrado": {"type": "boolean"}}},
            "messages": [{"role": "system", "content": INSTRUCAO},
                         {"role": "user", "content": f"Edital: {NOMES.get(edital, edital)}\n\n{texto}\n\nPERGUNTA: {pergunta}"}]}


def recortar(texto, afirmacao):
    """A frase do trecho com mais palavras em comum. Quem recorta é o código, então a citação nunca é inventada."""
    frases = [f for f in re.split(r"(?<=[.;:])\s+", texto) if len(f) > 25] or [texto]
    alvo = {t[:6] for t in termos(afirmacao)}
    return max(frases, key=lambda f: len(alvo & {t[:6] for t in termos(f)}))


def numeros(t):
    return {re.sub(r"\D", "", n).lstrip("0") or "0" for n in re.findall(r"\d+(?:[.,:]\d+)*", t)}


def sem_fonte(texto):
    """A pessoa não vê os trechos numerados, então "conforme o trecho 3" e "Fonte: 3" não ajudam."""
    texto = re.sub(r"[\s(,]*\b((conforme|segundo|de acordo com|no|nos|do|dos)\s+)?((o|os)\s+)?(trechos?|fontes?):?\s*\d+((,| e)\s*\d+)*\)?", "", texto, flags=re.I)
    return texto.strip()


def problema_no_texto(texto, fonte, pergunta):
    if not texto.strip() or texto.strip().endswith("?"):
        return "o modelo repetiu a pergunta em vez de responder"
    # shortcut: só confere números escritos com algarismos; "três dias" passa sem ser visto
    sobra = numeros(texto) - numeros(fonte) - numeros(pergunta)
    return f"número que não está no trecho: {', '.join(sorted(sobra))}" if sobra else None


def conferir(afirmacao, trechos, pergunta):
    """Devolve o problema da citação, ou None. Não percebe resposta incompleta nem interpretação errada."""
    if not 1 <= afirmacao["fonte"] <= len(trechos):
        return "o trecho citado não existe"
    return problema_no_texto(afirmacao["texto"], trechos[afirmacao["fonte"] - 1]["texto"], pergunta)


def chave(pedido, edital, conjunto):
    versao = sorted(l["sha256"] for l in csv.DictReader(open(RAIZ / "dados/editais.csv", encoding="utf-8")) if l["id"] == edital)
    pesos = ia.versao(pedido["model"])
    return hashlib.sha256(json.dumps([pedido, edital, conjunto, versao, pesos], sort_keys=True).encode()).hexdigest()


def pelo_texto(con, conjunto, pergunta, edital, cache=None, conversar=ia.conversar):
    ids = buscar(con, edital, pergunta)
    linha = "SELECT arquivo, pagina, texto FROM trechos WHERE id = ?"
    trechos = [dict(zip(("arquivo", "pagina", "texto"), con.execute(linha, (n,)).fetchone())) for n in ids]
    pedido = montar(pergunta, edital, trechos)
    guardada = None
    if cache:
        cache.execute("CREATE TABLE IF NOT EXISTS respostas (chave PRIMARY KEY, resposta)")
        k = chave(pedido, edital, conjunto)
        guardada = cache.execute("SELECT resposta FROM respostas WHERE chave = ?", (k,)).fetchone()
    if guardada:
        bruta = json.loads(guardada[0])
    else:
        bruta = conversar(pedido)
    saida = {"trechos": trechos, "do_cache": bool(guardada), "lidos": bruta["lidos"], "escritos": bruta["escritos"]}
    try:
        dados = json.loads(bruta["conteudo"])
        dados = {"afirmacoes": [{"texto": str(a["texto"]), "fonte": int(a["fonte"])} for a in dados["afirmacoes"]],
                 "resposta_curta": str(dados["resposta_curta"]), "encontrado": bool(dados["encontrado"])}
    except (ValueError, KeyError, TypeError):  # a escrita foi cortada no limite ou veio fora do formato
        return saida | {"situacao": "falhou", "afirmacoes": []}
    if cache and not guardada:
        cache.execute("INSERT INTO respostas VALUES (?,?)", (k, json.dumps(bruta)))
        cache.commit()
    feitas = []
    unicas = {a["texto"]: a for a in dados["afirmacoes"]}.values()  # o modelo às vezes repete a mesma frase
    for a in unicas if dados["encontrado"] else []:
        a["problema"] = conferir(a, trechos, pergunta)
        if 1 <= a["fonte"] <= len(trechos):
            t = trechos[a["fonte"] - 1]
            a |= {"arquivo": t["arquivo"], "pagina": t["pagina"], "citacao": recortar(t["texto"], a["texto"])}
        feitas.append(a)
    curta = sem_fonte(dados["resposta_curta"])
    citados = "\n".join(trechos[a["fonte"] - 1]["texto"] for a in feitas if 1 <= a["fonte"] <= len(trechos))
    problema = problema_no_texto(curta, citados, pergunta)
    situacao = "não encontrei" if not feitas else "com problema" if problema or any(a["problema"] for a in feitas) else "conferida"
    return saida | {"situacao": situacao, "afirmacoes": feitas, "curta": curta, "problema": problema}


def responder(conjunto, pergunta, cache=None, edital=None):
    """edital é o que a pessoa escolheu na tela; só vale se a pergunta não disser outro."""
    rota = rotear(pergunta)
    if edital and rota["caminho"] == "perguntar":
        rota = rotear(f"{pergunta} {NOMES[edital]}")
    portal = abrir(conjunto)
    if rota["caminho"] == "perguntar":
        return {"rota": rota, "texto": "De qual edital você está falando? Os que eu conheço: " + ", ".join(NOMES.values()) + ".", "avisos": []}
    if rota["caminho"] == "tabela":
        return {"rota": rota} | pela_tabela(portal, pergunta, rota)
    if len(rota["editais"]) > 1:
        return {"rota": rota, "texto": "Ainda não comparo editais pelo texto. Pergunte de um edital por vez.", "avisos": []}
    edital = rota["editais"][0]
    r = pelo_texto(sqlite3.connect(RAIZ / f"dados/{'publico' if ia.online() else 'indice'}_{conjunto}.sqlite"), conjunto, pergunta, edital, cache)
    avisos = [f"O programa não leu {l['arquivo']}, p. {l['pagina']}, que é uma imagem e pode mudar a resposta."
              for l in portal.execute("SELECT * FROM nao_lidas WHERE id = ?", (edital,))]
    linhas = [("NÃO CONFIRMADO: " if r.get("problema") else "") + r.get("curta", "")]
    for a in r["afirmacoes"]:
        linhas.append(f"{'NÃO CONFIRMADO: ' if a['problema'] else ''}{a['texto']}\n    “{a.get('citacao')}” ({a.get('arquivo')}, p. {a.get('pagina')})"
                      + (f"\n    Motivo: {a['problema']}." if a["problema"] else ""))
    vazias = {"não encontrei": "Não encontrei nos trechos que li.", "falhou": "Não consegui terminar a resposta. Tente perguntar de forma mais específica."}
    return {"rota": rota, "avisos": avisos, "texto": vazias.get(r["situacao"]) or "\n".join(linhas)} | r


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    r = responder(sys.argv[1], sys.argv[2], sqlite3.connect(RAIZ / "dados/cache.sqlite"))
    print(f"[{r['rota']['caminho']}{', do cache' if r.get('do_cache') else ''}]", r["texto"], *("! " + a for a in r["avisos"]), sep="\n")
