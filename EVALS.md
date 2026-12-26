# Avaliações

**Situação:** busca, roteamento e duas versões da resposta medidos nas perguntas de ajuste. Se a citação sustenta cada frase: **não medido ainda**. O teste final não rodou.

A busca está em [RETRIEVAL](RETRIEVAL.md). Aqui está o **roteamento**: a escolha entre a tabela do portal e o texto do edital.

## Resultado do roteamento

| Conjunto | O que ele mostra | Caminho certo |
|---|---|---|
| 60 perguntas de ajuste | As regras foram escritas olhando para elas. Prova pouco | 60 de 60 |
| 50 frases novas, primeira rodada | As regras nunca tinham visto. **Os erros foram usados para corrigir** | 42 de 50 |
| 60 frases novas, segundo conjunto | As regras corrigidas nunca tinham visto. **É o número que vale hoje** | **56 de 60** |

- 56 de 60 é 93%, com margem de 84% a 97%.
- As frases novas foram escritas por outro agente de IA, sem ver as regras nem a prova. **O Lucas não as conferiu.** Pessoas reais podem perguntar de outro jeito.
- Depois do segundo conjunto, as regras não mudaram.

## Os quatro erros que sobraram

| Era | Foi para | Pergunta |
|---|---|---|
| Tabela | Texto | Me diz a unidade da federação do órgão do edital da Peixe Vivo |
| Tabela | Texto | q tipo de licitação é a da serra do mel, pregao, concorrencia, dispensa? |
| Tabela | Texto | Epagri e Etice são do mesmo estado? |
| **Texto** | **Tabela** | Em que cidade vai ser prestado o serviço contratado pela Peixe Vivo? |

O último é o mais grave: o programa mostra a cidade do órgão, e a pergunta era sobre o local do serviço.
Nos outros três, o texto do edital ainda pode ter a resposta.

## As respostas da tabela

O Claude leu as 11 respostas de tabela das 60 perguntas e comparou com o gabarito. As 11 batem.
O aviso de divergência levou a corrigir uma delas (A18), com o ok do Lucas: o gabarito trazia só as 14h do portal, e o edital diz 13h45.
Cada resposta leva menos de um milésimo de segundo.

Duas falhas vistas nas frases novas, com o caminho certo e a resposta incompleta:

- "Quais passam de 1 milhão de reais?" lista todos os valores, sem filtrar.
- "Tem alguma concorrência ou é tudo pregão?" lista os cinco pregões, sem dizer que a Etice é a concorrência.

## O aviso de divergência

Foram 33 registros do PDF, cada um com página e trecho, comparados com o portal. **Quatro divergem:**

| Edital | Campo | Portal | PDF |
|---|---|---|---|
| Sefaz da Bahia | Fim das propostas | 04/11/2025, 14h | 04/11/2025, 13h45 (página 2) |
| Sefaz da Bahia | Valor estimado | R$ 6.268.215,08, igual à página 32 | R$ 6.268.247,96 (página 105) |
| Epagri | Modalidade | Pregão eletrônico | Procedimento de Licitação da Epagri (página 3) |
| Etice | Modalidade | Concorrência eletrônica | Procedimento de Licitação (página 1) |

O teste automático usa também o caso da Enap, que não está entre os 10 editais. O portal traz R$ 841.285,34, e o PDF, R$ 10.095.424,38.
O valor do portal é quase igual ao total **mensal** do PDF (R$ 841.285,36, página 24). O programa mostra os dois e avisa.

## A resposta escrita, primeira versão

O modelo qwen3:4b respondeu às 49 perguntas de texto. **24 saíram certas e completas.** O Claude deu as notas, comparando com o gabarito.
O Lucas ainda não revisou essas notas. Elas estão em `resposta/notas-ajuste-v1.json`.

| Nota | Quantas |
|---|---|
| Certa e completa (6 delas são recusas certas) | 24 |
| Incompleta | 11 |
| Errada | 10 |
| Recusou, mas a resposta existia | 3 |
| Compara editais pelo texto, o que ele ainda não faz | 1 |

| Tipo | Certas |
|---|---|
| Resposta direta no texto | 11 de 12 |
| Escrita com outras palavras | 4 de 9 |
| Resposta em mais de um lugar | 2 de 12 |
| Tabela dentro do PDF | 1 de 6 |
| Não está no edital | 6 de 9 |
| Junta vários editais | 0 de 1 |

**A conferência automática deixou passar erros.** Os 10 errados apareceram como "conferida". Ela só vê se a página existe e se os números estão no trecho.
Em A31, o modelo disse "24 horas" para avisar um vazamento. O número existe no trecho, mas fala de outra coisa.

A versão atual escreve uma resposta curta e direta antes das fontes e barra a repetição da pergunta.

## A resposta escrita, versão atual

**28 de 49 saíram certas e completas**, contra 24 na primeira. O Claude deu as notas, e o Lucas ainda não revisou.
Elas estão em `resposta/notas-ajuste-v2.json`, e as respostas, sem dados pessoais, em `resposta/respostas-ajuste-v2.json`.

| Nota | Primeira | Atual |
|---|---|---|
| Certa e completa | 24 | 28 |
| Incompleta | 11 | 9 |
| Errada | 10 | 11 |
| Recusou, mas a resposta existia | 3 | 0 |
| Compara editais pelo texto, o que ele ainda não faz | 1 | 1 |

| Tipo | Primeira | Atual |
|---|---|---|
| Resposta direta no texto | 11 de 12 | 11 de 12 |
| Escrita com outras palavras | 4 de 9 | 4 de 9 |
| Resposta em mais de um lugar | 2 de 12 | 3 de 12 |
| Tabela dentro do PDF | 1 de 6 | 4 de 6 |
| Não está no edital | 6 de 9 | 6 de 9 |
| Junta vários editais | 0 de 1 | 0 de 1 |

**O ganho é pequeno.** Cinco respostas passaram a certas e uma deixou de ser. São as mesmas perguntas usadas para ajustar, então isso não prova melhora em edital novo.

**O que ainda falha:**

- **Erro com cara de certo.** Das 11 erradas, 7 apareceram como "conferida". O aviso pegou 4, mas também marcou 3 respostas certas.
- **O caso mais grave é a A03.** O programa disse que a visita à Ancine é obrigatória, e ela é facultativa.
- **Regras espalhadas.** Só 3 de 12 saíram completas.
- **Texto cortado.** Em 4 respostas, uma frase longa terminou com letras chinesas. Suspeita: o limite de tamanho corta a escrita do modelo no meio.

A resposta típica levou 28 segundos (de 12 a 60).

## A resposta escrita, versão online

O mesmo programa, com o Gemma 4 26B na Cloudflare no lugar do Qwen3 4B: **39 de 49 certas e completas**, contra 28.
O Claude deu as notas sabendo qual IA respondeu, e o Lucas ainda não revisou. Elas estão em `resposta/notas-ajuste-nuvem-v1.json`.

| Nota | Qwen3 4B, local | Gemma 4 26B, online |
|---|---|---|
| Certa e completa | 28 | 39 |
| Incompleta | 9 | 7 |
| Errada | 11 | 1 |
| Recusou, mas a resposta existia | 0 | 1 |
| Compara editais pelo texto, o que ele ainda não faz | 1 | 1 |

| Tipo | Local | Online |
|---|---|---|
| Resposta direta no texto | 11 de 12 | 12 de 12 |
| Escrita com outras palavras | 4 de 9 | 6 de 9 |
| Resposta em mais de um lugar | 3 de 12 | 6 de 12 |
| Tabela dentro do PDF | 4 de 6 | 6 de 6 |
| Não está no edital | 6 de 9 | 9 de 9 |
| Junta vários editais | 0 de 1 | 0 de 1 |

- **Onze respostas melhoraram e nenhuma piorou.** Uma diferença assim por acaso seria rara (cerca de 1 em 1.000, teste de sinais).
- **A busca é a mesma.** Os vetores da Cloudflare saíram iguais aos do computador em 11 trechos comparados. O ganho vem do modelo que escreve.
- **A errada é a A06:** o consórcio em Serra do Mel. A retificação que proíbe é uma imagem que o programa não lê. A tela avisa que há uma página não lida.
- **A conferência ainda falha:** das 8 erradas ou incompletas, as 8 apareceram como "conferida". As 3 marcadas com problema estavam certas.
- **Velocidade:** a resposta típica levou 3,7 segundos (de 1,6 a 7,3), contra 28 no computador.
- **Uso da cota:** cerca de 25 unidades por pergunta. A cota grátis de 10 mil por dia daria perto de 400 perguntas.

São as perguntas usadas no ajuste. O teste final, com editais novos, ainda não rodou.

**As 108 respostas prontas da tela não têm nota.** Foram escritas pela mesma IA: 95 conferidas pelo código, 7 com aviso e 6 "não encontrei".
O Claude leu todas atrás de defeitos e comparou só algumas com o edital. Uma é fraca: na Ancine, "exige amostra?" recebeu "Sim", mas o edital só traz a regra geral.

## Como repetir

Feito em 26/12/2026. Não usa modelo de IA.

```
python tabela/testar.py
python tabela/medir.py prova/ajuste.json --respostas
python tabela/medir.py tabela/frases_novas_2.json
python tabela/tabela.py ajuste "Até quando posso mandar proposta para a Sefaz da Bahia?"
```

## O que não foi testado

- **Nome do órgão escrito de outro jeito.** As regras reconhecem só o nome da lista. "Fazenda da Bahia" não é achado, e o programa pergunta de qual edital se trata. Com o nome da lista, não errou o edital nenhuma vez.
- **Os quatro editais do teste final.** Faltam os nomes deles e os valores do PDF conferidos.
- **Erro na conferência do PDF.** O teste prova que o trecho está na página. O valor foi lido e digitado pelo Claude, e o Lucas ainda não revisou.
