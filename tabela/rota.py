"""Roteamento: decide se a pergunta vai para a tabela do portal ou para o texto. Só regras, sem IA.

Na dúvida, vai para o texto (RAG), porque ele mostra o trecho e a página.
"""
import re
import unicodedata

# como cada órgão é chamado nas perguntas
NOMES = {"sefaz-ba": "Sefaz da Bahia", "epagri": "Epagri", "ancine": "Ancine", "peixe-vivo": "Peixe Vivo",
         "serra-do-mel": "Serra do Mel", "etice-ce": "Etice"}

# assuntos que só o texto do edital responde, mesmo quando a frase fala em valor, prazo ou proposta
DO_TEXTO = r"""validade|valer|valid[ao]|esclarec|impugn|recurso|recorr|multa|sanc|penal|garantia|caucao|segur[oa]|reajust|corrig|indice
|ajustad|readequad|negoci|lance|disputa|desempat|desclass|inexequi|exequi|atestad|capital|patrimon|habilita|document|consorci|subcontrat
|visita|vistoria|certid|outros? estados?|conselho|dotac|amostra|conceito|contrato|assin|paga|fatur|nota fiscal|adiant|mensal|por mes|unitari|item|lote|hora tecnica|salari
|tabela|planilha|por que|porque|motivo|justific|como (e|foi|sera|se)\b|alterar|trocar|substitu|retirar|desist|cancel|exig|precisa ter
|esta(r|o)? (em|a) dia|criterio|julgamento|resultado|entreg(?!\w* (a |as |minha |sua )?propost)"""
DO_TEXTO = DO_TEXTO.replace("\n", "")

ENVIO = r"(propost|receb|particip|licitac|edital|editais|pregao|inscri)"
CAMPOS = [  # a ordem importa: o mais específico vem antes
    ("orcamento_sigiloso", r"sigil|secret|(divulg|public|revel|esconde|inform)\w* o (valor|orcamento)|(valor|orcamento)( \w+)? (e|foi|esta) (abert|public|divulgad)"),
    ("modalidade", r"modalidade|(pregao|concorrencia|dispensa) ou |(e|sao|foi|sera)( \w+)? (um |uma |por )?(pregao|pregoes|concorrencia)|(por|usam?) (pregao|concorrencia)"),
    ("valor_estimado", r"valor(es)?( \w+)? (estimad|previst|de referencia)|valor(es)? (total )?(da|do|de cada|das|dos) (licitac|edital|editais|contratac|pregao)"
                       r"|(maior|menor|total)( em)? (valor|orcamento)|orcamento|quanto\b.*\b(preve|pretende|estima|vai|quer)\w*( \w+)? (gastar|custar|pagar)|mais (car|barat)[oa]"),
    ("encerramento_propostas", rf"(ate (quando|que (dia|hora|data))|prazo|ultim[oa] (dia|data|hora)|data (limite|final)|termin|acab|encerr|fech|limite|fim)\w*\b.*{ENVIO}"
                               rf"|{ENVIO}.*\b(ate (quando|que)|termin|acab|encerr|fech)"),
    ("abertura_propostas", rf"(a partir de|desde) (quando|que)\b.*{ENVIO}|(comec|inici|abr)\w*\b.*{ENVIO}|{ENVIO}.*\b(comec|inici|abr)"),
    ("municipio", r"(qual|que|quais) (e )?([ao]s? )?(cidade|municipio)s?|(cidade|municipio)s? (do|de cada|dos) (orgao|edital|editais)|(fica|sediad|localizad)\w* (onde|em que)|onde fica"),
    ("uf", r"\buf\b|\b(nordeste|sudeste|sul|norte|centro-oeste|regiao)\b|(qual|que|quais) (e )?(os? )?estados?\b|\bestados? (do|de cada|dos|da|fica)\b"),
]
OPERACOES = [("soma", r"soma|somad|juntos|no total|total d(os|as)"), ("maior", r"\bmaior|mais (car|alt)|ultim[oa]|mais tarde|por ultimo"), ("menor", r"\bmenor|mais (barat|baix)|primeir[oa]|mais cedo|antes")]


def simples(t):
    t = unicodedata.normalize("NFD", t.lower())
    return " ".join("".join(c for c in t if not unicodedata.combining(c)).split())


def rotear(pergunta, nomes=NOMES):
    """Devolve caminho, campo, operação, editais e o motivo, para dar para explicar cada decisão."""
    p = simples(pergunta)
    editais = [i for i, n in nomes.items() if re.search(rf"\b{re.escape(simples(n))}\b", p)]
    for i in editais:
        p = re.sub(rf"\b{re.escape(simples(nomes[i]))}\b", "x", p)
    varios = len(editais) != 1 and (len(editais) > 1 or bool(re.search(r"\b(editais|licitacoes|orgaos|pregoes)\b|\b(qual|que|algum|cada|nenhum) (edital|licitacao|orgao|pregao)\b(?! x)", p)))
    rota = {"caminho": "rag", "campo": None, "operacao": None, "editais": editais or (list(nomes) if varios else [])}
    if not rota["editais"]:
        return rota | {"caminho": "perguntar", "motivo": "a pergunta não diz qual edital"}
    if m := re.search(DO_TEXTO, p):
        return rota | {"motivo": f"“{m[0]}” é assunto do texto"}
    campo = next((c for c, regra in CAMPOS if re.search(regra, p)), None)
    if not campo:
        return rota | {"motivo": "não pede um campo do portal"}
    operacao = next((o for o, regra in OPERACOES if re.search(regra, p)), "listar") if varios else "ver"
    return rota | {"caminho": "tabela", "campo": campo, "operacao": operacao, "motivo": f"pede o campo {campo}"}
