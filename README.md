# Leitor de editais com citação

**Pergunte a um edital de licitação e receba a resposta com a página de onde ela saiu.**

### [▶ Abrir o aplicativo](https://rag-project-edital-reader.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-tela-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-dados-003B57?logo=sqlite&logoColor=white)
![Custo](https://img.shields.io/badge/custo-zero-2E7D32)

Editais públicos têm dezenas de páginas, e a regra que elimina uma empresa pode estar em qualquer uma delas.
Este projeto usa **RAG** (*Retrieval-Augmented Generation*, ou geração apoiada em busca): o programa **primeiro procura**
os trechos do edital que tratam da pergunta e **só depois** pede que uma IA responda, usando apenas esses trechos.

Uma IA que responde de memória pode inventar. Aqui, cada resposta mostra a página e a frase original, para a pessoa conferir.
Quando não acha a informação, o programa diz que não encontrou.

<p align="center">
  <img src="docs/tela.jpg" width="620" alt="Tela do aplicativo: a pessoa escolhe o edital, o assunto e a pergunta, e recebe a resposta com a página citada">
</p>

**Índice:** [Experimente](#experimente-em-um-minuto) · [Como funciona](#como-funciona) · [Resultados](#resultados) · [Limites](#limites) ·
[Use com os seus documentos](#use-com-os-seus-documentos) · [Como rodar](#como-rodar) · [Decisões](#decisões-de-projeto) · [Próximos passos](#próximos-passos)

## Experimente em um minuto

Abra o [aplicativo](https://rag-project-edital-reader.streamlit.app/) e siga este caminho:

1. **Escolha um edital** e clique em uma pergunta pronta, como *"É permitida a subcontratação?"*.
2. **Abra a página citada**, logo abaixo da resposta, e compare com a frase original.
3. **Escreva uma pergunta sua**, como *"A equipe pode trabalhar de casa?"*, no edital da Sefaz da Bahia.
4. **Vá em "Comparar os seis"** e pergunte qual edital tem o maior valor. Essa resposta sai de uma tabela, sem IA.

São seis editais reais, publicados no portal oficial de contratações, o [PNCP](https://pncp.gov.br):

| Edital oficial | O que contrata | Páginas usadas |
|---|---|---|
| [Sefaz da Bahia](https://pncp.gov.br/app/editais/13937032000160/2025/2124) | Engenharia e ciência de dados, IA | 107 |
| [Epagri (SC)](https://pncp.gov.br/app/editais/83052191000162/2027/1) | Software e ciência de dados | 81 |
| [Ancine](https://pncp.gov.br/app/editais/04884574000120/2026/22) | Suporte de TI | 57 |
| [Agência Peixe Vivo (MG)](https://pncp.gov.br/app/editais/09226288000191/2026/21) | Computação em nuvem | 28 |
| [Serra do Mel (RN)](https://pncp.gov.br/app/editais/12755971000120/2026/100) | Software em nuvem para escolas | 80 |
| [Etice (CE)](https://pncp.gov.br/app/editais/07954480000179/2026/20527) | IA generativa | 89 |

## Como funciona

```mermaid
flowchart TD
    A[Pessoa escolhe um edital e faz uma pergunta] --> B{Roteamento por regras, sem IA}
    B -->|Valor, datas, cidade, modalidade ou sigilo| C[(Tabela do portal público)]
    B -->|Regras e exigências| D[Busca por sentido: bge-m3]
    B -->|Não disse o edital| P[Pergunta de qual edital se trata]
    C --> E{O PDF confirma o portal?}
    E -->|Sim| R[Resposta na tela]
    E -->|Não| F[Mostra os dois valores e avisa]
    F --> R
    I[(Índice: trechos do edital com a página)] --> D
    D --> G[8 trechos mais parecidos]
    G --> K{Já respondeu isso antes?}
    K -->|Sim| R
    K -->|Não| H[A IA escreve a resposta e aponta os trechos]
    H --> J{Conferência por código}
    J -->|Números e trechos conferem| R
    J -->|Não conferem| N[Mostra como não confirmado]
    N --> R
```

**Preparação, feita uma vez**

1. Baixa os PDFs pelos links oficiais.
2. Lê página por página e marca as que não têm texto, como as escaneadas.
3. Corta cada página em trechos de até 900 letras. Um trecho nunca mistura duas páginas, para a citação ser exata.
4. Transforma cada trecho em uma lista de números que representa o sentido dele. Textos parecidos ficam com números parecidos.

**A cada pergunta**

1. **Roteamento.** Regras em Python decidem o caminho. Quem pergunta o valor estimado não precisa de IA: a tabela responde na hora.
2. **Busca.** Acha os 8 trechos de sentido mais parecido com a pergunta.
3. **Resposta.** A IA lê só esses trechos, escreve uma resposta curta e diz qual trecho usou.
4. **Conferência.** O código recorta a frase original do edital e verifica se os números da resposta estão no trecho.
5. **Avisos.** O programa avisa quando o portal e o PDF divergem e quando há página que ele não leu.

### Duas versões, o mesmo programa

| | No computador | Online |
|---|---|---|
| Branch | [`versao-local`](https://github.com/lucasmnzs/leitor-de-editais/tree/versao-local) | [`online-cloudflare`](https://github.com/lucasmnzs/leitor-de-editais/tree/online-cloudflare) |
| Quem escreve a resposta | Qwen3 4B, pelo [Ollama](https://ollama.com) | Gemma 4 26B, na [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) |
| Quem faz a busca | bge-m3 | bge-m3 |
| Onde fica a tela | Seu computador | Streamlit Community Cloud |
| Tempo típico por resposta nova | 28 segundos | 4 segundos |
| Custo | Zero | Zero, dentro da cota grátis diária |

## Resultados

O projeto tem uma prova com **100 perguntas e gabarito**, escrita antes da busca: 60 para ajustar o programa e 40 guardadas para o teste final,
em quatro editais que ele nunca viu. Das 60, 11 são respondidas pela tabela e 49 pelo texto.

| Respostas de texto, nas perguntas de ajuste | No computador | Online |
|---|---|---|
| Certas e completas | 28 de 49 | **39 de 49** |
| Incompletas | 9 | 7 |
| Erradas | 11 | 1 |
| Disse que não achou, mas a resposta existia | 0 | 1 |
| Comparação entre editais, que ele ainda não faz | 1 | 1 |

| Outras partes | Resultado |
|---|---|
| Escolher o caminho certo (tabela ou texto) | 56 de 60 frases inéditas |
| Trazer todos os trechos necessários | 29 de 40 perguntas de ajuste |
| Teste final, nos quatro editais guardados | ainda não rodou |

**Como ler estes números.** São as mesmas perguntas usadas para ajustar o programa, então o resultado em editais novos pode ser pior.
As notas das respostas foram dadas por uma IA (Claude), comparando cada uma com o gabarito. A minha revisão dessas notas ainda está pendente.

Detalhes: [respostas e roteamento](EVALS.md) · [versão online](https://github.com/lucasmnzs/leitor-de-editais/blob/online-cloudflare/EVALS.md) · [busca](RETRIEVAL.md)

## Limites

- **Regras espalhadas são o ponto fraco.** Quando a resposta está em mais de um lugar, só 6 de 12 saíram completas na versão online.
- **A conferência por código não entende o texto.** Ela pega número trocado, mas não interpretação errada nem resposta incompleta.
- **Página escaneada não é lida.** Em Serra do Mel, uma correção do edital é uma imagem. O programa avisa, mas não sabe o que ela diz.
- **Só conhece estes seis editais.** Ainda não dá para enviar o seu.
- **Não é parecer jurídico.** Confira sempre a página citada.

## Use com os seus documentos

**A IA não foi treinada com os editais.** Ela já vem pronta e consulta os trechos na hora de responder, como quem faz uma prova com consulta.
Por isso dá para trocar os documentos sem treinar nada: o que se refaz é a preparação.

**O que serviu de material aqui**

- Os [seis editais oficiais](#experimente-em-um-minuto) da tabela lá em cima, baixados do PNCP, e os dados que o próprio portal publica sobre eles.
- Modelos abertos: [bge-m3](https://huggingface.co/BAAI/bge-m3) para a busca, e [Qwen3](https://ollama.com/library/qwen3) ou
  [Gemma 4](https://developers.cloudflare.com/workers-ai/models/gemma-4-26b-a4b-it/) para escrever.

**Onde a mesma ideia serve**

| Documentos | Pergunta de exemplo |
|---|---|
| Contratos e aditivos | Qual é a multa se eu cancelar antes do prazo? |
| Políticas internas e manuais de RH | Quantos dias tenho para pedir reembolso? |
| Manuais técnicos | O que significa este código de erro? |
| Normas e regulamentos | Em que caso esta exigência não se aplica? |

São ideias de uso. Só os editais foram testados.

**O que trocar**

| Para mudar | Mexa em |
|---|---|
| Os documentos | `dados/editais.csv`: nome, link do PDF e impressão digital (sha256) de cada arquivo |
| Os nomes que o programa reconhece na pergunta | `NOMES`, em `tabela/rota.py` |
| Os assuntos e as perguntas prontas | `resposta/assuntos.json` |
| As instruções para a IA | `INSTRUCAO`, em `resposta/perguntar.py` |
| O modelo que escreve | `ia.py` |
| Os campos respondidos sem IA, como valor e data | `dados/portal_ajuste.csv` e as regras de `tabela/rota.py` |
| A prova | `prova/ajuste.json`, com perguntas e respostas dos seus documentos |

**Quanto trabalho dá.** Outro edital do PNCP é o caso mais simples. Outro tipo de documento pede mexer no código, porque a tela
espera os campos do portal. Ainda não existe um botão para enviar o seu PDF.

**Dois cuidados.** Refaça a prova: os acertos daqui não valem para os seus documentos. E, se eles forem sigilosos, use a versão que roda
no computador, porque a online envia a pergunta e os trechos para a Cloudflare.

## Como rodar

**Você precisa de:** Python 3.12 ou mais novo, [Ollama](https://ollama.com/download) aberto e perto de 4 GB livres em disco para os modelos.
Testado no Windows 11, com 16 GB de memória e uma placa RX 580. Sem placa de vídeo, não foi testado.

```
git clone -b versao-local https://github.com/lucasmnzs/leitor-de-editais.git
cd leitor-de-editais
pip install -r requirements.txt
ollama pull qwen3:4b
ollama pull bge-m3
python coleta/preparar.py ajuste
python busca/indexar.py ajuste
python -X utf8 -m streamlit run app.py
```

O navegador abre em `http://localhost:8501`. Para publicar a sua versão online, siga o
[passo a passo](https://github.com/lucasmnzs/leitor-de-editais/blob/online-cloudflare/PUBLICAR.md).

**Testes**

```
python tabela/testar.py
python busca/testar.py
python resposta/testar.py
```

## Organização

| Pasta | O que tem |
|---|---|
| `coleta/` | Busca, download e leitura dos editais |
| `busca/` | Índice e as quatro formas de buscar que foram comparadas |
| `tabela/` | Roteamento, tabela do portal e aviso de divergência |
| `resposta/` | Pedido à IA, conferência da citação e cache |
| `prova/` | As 100 perguntas com gabarito |
| `dados/` | Lista dos editais, campos do portal e valores conferidos no PDF |
| `diario/` | O que deu errado e o que mudou por causa disso |

**Dados pessoais.** Os editais são públicos, mas trazem nome, CPF e matrícula de servidores. Os PDFs não estão aqui, e a versão online usa
um texto sem esses dados. O programa baixa tudo dos links oficiais e só aceita o arquivo se ele for idêntico ao que foi usado nas medidas.

## Decisões de projeto

- **Nem tudo é RAG.** Campo do portal vai para uma consulta simples, mais rápida e sem texto escrito por IA.
- **A prova veio antes da busca**, para eu não escrever perguntas que o programa já sabia responder.
- **Trocar o modelo valeu mais que ajustar as instruções.** As mudanças no pedido à IA levaram de 24 para 28 acertos. O modelo maior levou a 39, com a mesma busca.
- **Reordenar os trechos ficou de fora.** Empatou com a busca simples e levava 6,5 segundos por pergunta.
- **Sem banco vetorial.** São cerca de 2 mil trechos. O NumPy compara todos em menos de um segundo.

O desenho completo está no [detalhamento](detalhamento.md), e os tropeços estão no [diário](diario/2026-12-26.md).

## Próximos passos

- [ ] Rodar o teste final, com as 40 perguntas guardadas
- [ ] Medir se a citação sustenta cada frase da resposta
- [ ] Comparar "RAG para tudo" com "tabela + RAG"
- [ ] Ler páginas escaneadas
- [ ] Comparar editais pelo texto

---

Feito por [lucasmnzs](https://github.com/lucasmnzs) com apoio do Claude Code.
