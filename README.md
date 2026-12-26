# Leitor de editais com citação

Um programa que responde perguntas sobre editais de licitação e **mostra a página** de onde tirou a resposta.
Quando não acha a informação, ele diz que não encontrou.

![Tela do programa: escolha do edital, resumo e perguntas por assunto](docs/tela.jpg)

> Esta branch também funciona online, com a IA gratuita da Cloudflare: veja [PUBLICAR](PUBLICAR.md).
>
> **Sem as chaves da Cloudflare, ela roda no seu computador, sem internet e sem custo por uso.** A IA é o modelo [Qwen3 4B](https://ollama.com/library/qwen3),
> executado pelo [Ollama](https://ollama.com). A internet só é usada para baixar os editais e os modelos.

## O problema

Uma empresa recebe um edital e precisa decidir se vale participar. A resposta está espalhada por dezenas de páginas:
prazos, exigências, multas e garantias. Este projeto ajuda nessa leitura. Ele não dá parecer jurídico.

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
    K -->|Não| H[Qwen3 4B escreve a resposta e aponta os trechos]
    H --> J{Conferência por código}
    J -->|Números e trechos conferem| R
    J -->|Não conferem| N[Mostra como não confirmado]
    N --> R
```

**Preparação, feita uma vez**

1. Baixa os PDFs pelos links oficiais do [PNCP](https://pncp.gov.br), o portal público de contratações.
2. Lê página por página e marca as que não têm texto, como as escaneadas.
3. Corta cada página em trechos de até 900 letras. Um trecho nunca mistura duas páginas, para a citação ser exata.
4. Transforma cada trecho em uma lista de números que representa o sentido dele.

**A cada pergunta**

1. **Roteamento.** Regras em Python decidem o caminho. Quem pergunta o valor estimado não precisa de IA: a tabela responde na hora.
2. **Busca.** Acha os 8 trechos de sentido mais parecido com a pergunta.
3. **Resposta.** O Qwen lê só esses trechos, escreve uma resposta curta e diz qual trecho usou.
4. **Conferência.** O código recorta a frase original do edital e verifica se os números da resposta estão no trecho.
5. **Avisos.** O programa avisa quando o portal e o PDF divergem e quando há página que ele não leu.

Essa técnica se chama **RAG**: buscar trechos de um texto e pedir que a IA responda com base neles.

## Resultados até agora

São 100 perguntas com gabarito: 60 para ajustar o programa e 40 guardadas para o teste final, em editais que ele nunca viu.

| O que foi medido | Resultado |
|---|---|
| Escolher o caminho certo | 56 de 60 frases inéditas |
| Trazer todos os trechos necessários | 29 de 40 perguntas de ajuste |
| Resposta certa e completa, primeira versão | 24 de 49 perguntas de ajuste |
| Resposta certa e completa, versão atual no computador (Qwen3 4B) | 28 de 49 perguntas de ajuste |
| Resposta certa e completa, versão online (Gemma 4 26B) | 39 de 49 perguntas de ajuste |
| Teste final, nos quatro editais guardados | não rodou ainda |

**Onde ele falha:** regras espalhadas em mais de um lugar e tabelas dentro do PDF. A conferência por código pega número trocado,
mas **não** pega interpretação errada nem resposta incompleta: das 11 respostas erradas, 7 passaram como conferidas. Confira sempre a página citada.

Os detalhes estão em [EVALS](EVALS.md) e [RETRIEVAL](RETRIEVAL.md).

## Como rodar

**Você precisa de:** Python 3.12 ou mais novo, [Ollama](https://ollama.com/download) aberto e perto de 4 GB livres em disco para os modelos.
Testado no Windows 11, com 16 GB de memória e uma placa RX 580. Nela, a resposta típica levou 28 segundos (de 12 a 60). Sem placa de vídeo, não foi testado.

```
pip install -r requirements.txt
ollama pull qwen3:4b
ollama pull bge-m3
python coleta/preparar.py ajuste
python busca/indexar.py ajuste
python -X utf8 -m streamlit run app.py
```

O navegador abre em `http://localhost:8501`. Escolha um edital, escolha um assunto e clique em uma pergunta, ou escreva a sua.

Para deixar as perguntas prontas já respondidas, rode `python resposta/gravar.py ajuste`. Demora perto de uma hora.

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

Os PDFs e o texto deles não estão aqui, porque trazem nomes de pessoas. O programa baixa tudo dos links oficiais e só aceita
o arquivo se ele for idêntico ao que foi usado nas medidas.

## Decisões que eu defenderia em uma entrevista

- **Nem tudo é RAG.** Campo do portal vai para uma consulta simples, mais rápida e sem risco de invenção.
- **A prova veio antes da busca**, para eu não escrever perguntas que o programa já sabia responder.
- **Reordenar os trechos ficou de fora.** Empatou com a busca simples e levava 6,5 segundos por pergunta.
- **Sem banco vetorial.** São cerca de 2 mil trechos. O NumPy compara todos em menos de um segundo.

O desenho completo está no [detalhamento](detalhamento.md).
