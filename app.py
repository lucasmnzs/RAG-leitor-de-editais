"""Tela do leitor de editais. Uso: python -m streamlit run app.py (com o Ollama ligado)"""
import csv
import json
import os
import sqlite3
import sys
from pathlib import Path

import streamlit as st

RAIZ = Path(__file__).parent
os.chdir(RAIZ)  # os módulos leem dados/ a partir daqui
sys.path.append(str(RAIZ / "resposta"))
from perguntar import NOMES, abrir, ia, responder
from tabela import avisos, valor_do_portal

ASSUNTOS = json.loads(Path("resposta/assuntos.json").read_text(encoding="utf-8"))
PRONTAS = Path("resposta/prontas.json")
PRONTAS = json.loads(PRONTAS.read_text(encoding="utf-8")) if PRONTAS.exists() else {}
OBJETOS = {l["id"]: l["objeto"] for l in csv.DictReader(open("dados/editais.csv", encoding="utf-8"))}
COMPARAR = ["Qual dos editais tem o maior valor estimado?", "Quais editais têm orçamento sigiloso?", "Quais editais são do Nordeste?",
            "Qual edital é o último a fechar o recebimento de propostas?", "Quanto somam os valores estimados dos editais?"]
RESUMO = {"valor_estimado": "Valor estimado", "encerramento_propostas": "Propostas até", "modalidade": "Tipo de disputa", "municipio": "Cidade"}


def cifrao(t):
    return t.replace("$", "\\$")  # senão o Streamlit lê o texto entre dois cifrões como fórmula


def mostrar(pergunta, edital=None):
    st.subheader(pergunta)
    try:
        with st.spinner("Lendo o edital. Na primeira vez, leva perto de meio minuto."):
            r = PRONTAS.get(f"{edital}|{pergunta}") or responder("ajuste", pergunta, sqlite3.connect("dados/cache.sqlite"), edital)
    except (OSError, KeyError, TypeError):  # sem conexão, limite do dia ou resposta em outro formato
        st.error("A IA gratuita não respondeu. O limite de uso de hoje pode ter acabado. As perguntas prontas continuam funcionando."
                 if ia.online() else "Não consegui falar com o Ollama. Abra o programa Ollama e tente de novo.")
        return
    if r.get("afirmacoes"):
        with st.container(border=True):
            st.text(r["curta"])
            if r["problema"]:
                st.warning(f"Não confirmado: {r['problema']}.")
        st.caption("De onde saiu")
        for a in {(a.get("pagina"), a.get("citacao")): a for a in r["afirmacoes"]}.values():
            with st.expander(f"Página {a.get('pagina')} do edital" + (" (não confirmado)" if a["problema"] else "")):
                st.text(a.get("citacao"))
                st.caption(f"{a.get('arquivo')}" + (f". Problema: {a['problema']}." if a["problema"] else ""))
        st.caption("Resposta escrita por IA. Pode faltar parte da regra: confira a página.")
    else:
        st.text(r["texto"])
        if r["rota"]["caminho"] == "tabela":
            st.caption("Tirado da tabela do portal público, sem IA.")
    for aviso in r["avisos"]:
        (st.warning if "DIVERG" in aviso or "não leu" in aviso else st.caption)(cifrao(aviso))


def escolher(perguntas, chave):
    """Botões de perguntas prontas e um campo livre. Devolve a última pergunta feita."""
    for p in perguntas:
        if st.button(p, key=f"{chave}-{p}", width="stretch"):
            st.session_state[chave] = p
    if livre := st.chat_input("Ou escreva a sua pergunta", max_chars=300, key=f"{chave}-livre"):
        st.session_state[chave] = livre
    return st.session_state.get(chave)


@st.fragment  # cada aba atualiza sozinha, sem esperar a outra
def explorar():
    edital = st.selectbox("1. Escolha um edital real", list(NOMES), format_func=lambda i: f"{NOMES[i]}: {OBJETOS[i]}")
    portal = abrir("ajuste")
    linha = portal.execute("SELECT * FROM portal WHERE id = ?", (edital,)).fetchone()
    with st.container(border=True):
        colunas = st.columns(2)
        for n, (campo, rotulo) in enumerate(RESUMO.items()):
            colunas[n % 2].markdown(f"{rotulo}  \n**{cifrao(valor_do_portal(linha, campo))}**")
        todos = dict.fromkeys(a for campo in RESUMO for a in avisos(portal, [edital], campo) if "DIVERG" in a or "não leu" in a)
        if todos:
            with st.expander(f"Atenção: {len(todos)} ponto(s) para conferir neste edital", icon=":material/warning:"):
                for aviso in todos:
                    st.markdown(cifrao(aviso))
        st.markdown(f"[Ver no portal público]({linha['link_pncp']})")
    assunto = st.pills("2. Escolha um assunto", list(ASSUNTOS), default=next(iter(ASSUNTOS)), required=True)
    st.caption(ASSUNTOS[assunto]["explica"])
    st.text("3. Clique em uma pergunta")
    if feita := escolher(ASSUNTOS[assunto]["perguntas"], f"{edital}-{assunto}"):
        mostrar(feita, edital)


@st.fragment
def comparar():
    st.caption("Estas respostas saem na hora, de uma tabela com os dados do portal público. Não usam IA.")
    if feita := escolher(COMPARAR, "varios"):
        mostrar(feita)


st.set_page_config(page_title="Leitor de editais", page_icon=":material/description:")
st.title("Leitor de editais")
st.markdown("Quando o governo quer contratar um serviço, publica um **edital**: dezenas de páginas com as regras da disputa. "
            "Aqui você pergunta, e o programa responde **mostrando a página** de onde tirou a resposta.")

um, varios, sobre = st.tabs(["Explorar um edital", "Comparar os seis", "Como funciona"])

with um:
    explorar()
with varios:
    comparar()
with sobre:
    onde = "na Cloudflare" if ia.online() else "no próprio computador"
    st.markdown(f"""
1. **Regras simples** decidem o caminho. Valor, data e cidade vêm de uma tabela. O resto vem do texto do edital.
2. **A busca** acha os 8 trechos mais parecidos com a pergunta.
3. **Uma IA gratuita**, que roda {onde}, escreve a resposta e aponta o trecho usado.
4. **O programa confere** se os números da resposta estão no trecho. Se não estiverem, ele avisa.

**O que já foi medido**, com a versão que roda no computador

| Parte | Resultado |
|---|---|
| Escolher o caminho certo | 56 de 60 perguntas inéditas |
| Achar todos os trechos necessários | 29 de 40 perguntas de ajuste |
| Resposta certa e completa, primeira versão | 24 de 49 perguntas de ajuste |
| Resposta certa e completa, versão atual | 28 de 49 perguntas de ajuste |

O programa apoia a leitura. Ele não dá parecer jurídico.
""")
