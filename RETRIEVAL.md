# Busca

A busca escolhe os trechos do edital que o modelo vai ler. Se o trecho certo não chega, o modelo não tem como acertar.

**Situação:** medida nas 40 perguntas de ajuste em que a resposta está no texto. O teste final ainda não rodou.

## Como funciona

1. **Cortar.** Cada página vira trechos de até 900 letras, com 200 repetidas entre um e outro. Um trecho nunca junta duas páginas, para a citação ser exata. São 2.103 trechos nos seis editais de ajuste.
2. **Filtrar.** A busca só olha o edital da pergunta e as versões que valem.
3. **Tirar o nome do órgão da pergunta.** O filtro já escolheu o edital. O nome só puxava as páginas que mais o repetem.
4. **Buscar por sentido.** O modelo bge-m3 transforma a pergunta e cada trecho em uma lista de 1.024 números. Textos de sentido parecido ficam com números parecidos. Vão os 8 trechos mais próximos.

## Pergunta de exemplo

"Se dados das pessoas vazarem, em quanto tempo a empresa tem de avisar a Etice?" O edital não usa a palavra "vazar". Ele diz "incidente de segurança".

| Como foi perguntado | Posição do trecho certo (página 33) |
|---|---|
| A pergunta acima | 1º |
| "incidente de segurança com dados pessoais: prazo de comunicação" | 2º |
| "prazo p/ comunicar vazamento de dado" | 6º |

## As quatro formas comparadas

Uma pergunta só conta como certa se **todas** as provas do gabarito chegarem.

| Forma | Com 5 trechos | Com 8 trechos | Tempo por busca |
|---|---|---|---|
| Só palavras | 20 de 40 | 22 de 40 | menos de 0,1 s |
| **Só sentido (escolha sugerida)** | **25 de 40** | **29 de 40** | **cerca de 0,2 s** |
| As duas juntas | 25 de 40 | 27 de 40 | cerca de 0,2 s |
| As duas, com reordenação | 27 de 40 | 29 de 40 | cerca de 6,5 s |

- **Reordenar não compensou.** Com 8 trechos, empata com a busca por sentido e demora bem mais.
- **O maior ganho foi o mais simples.** Com 5 trechos, tirar o nome do órgão levou a busca por sentido de 17 para 25 acertos, e a por palavras, de 9 para 20.
- **As diferenças pequenas podem ser sorte.** São 40 perguntas. Com 8 trechos, sentido contra palavras teve 7 ganhos e nenhuma perda. Sentido contra reordenação teve 3 para cada lado.

## Onde ela falha

Com 8 trechos, 11 das 40 perguntas ficam sem alguma prova. Em 8 delas chega ao menos uma.

| Tipo de pergunta | Todas as provas chegaram |
|---|---|
| Resposta direta no texto | 12 de 12 |
| Tabela dentro do PDF | 6 de 6 |
| Resposta em mais de um lugar | 7 de 12 |
| Escrita com outras palavras | 3 de 9 |
| Junta vários editais | 1 de 1 |

- **Palavra muito diferente (A03, A04):** "ir até conhecer o local" não achou "vistoria", e "passar parte do serviço para outra empresa" não achou a regra de subcontratação.
- **Resposta espalhada (A13, A41, A51):** chega uma parte da regra e falta a outra. É o caso mais perigoso, porque a resposta parece completa.
- **Página escaneada (A06):** a retificação de Serra do Mel é uma imagem. Nenhuma forma de busca a acha.

## Quando ele não encontra

A busca **sempre** devolve 8 trechos, mesmo quando a resposta não existe. Dizer "não encontrei" é trabalho da etapa 5 e ainda não foi medido.

## Limites desta medida

- O edital certo foi informado. A escolha do edital foi medida à parte, em [EVALS](EVALS.md).
- As escolhas foram feitas olhando estas mesmas perguntas. Por isso o número tende a ser otimista.
- A régua é rígida: exige o trecho exato do gabarito. Se a mesma regra está repetida em outra página, conta como erro.
- O filtro de versão passou num teste com dados inventados. Nos seis editais, nenhum arquivo indexado está marcado como substituído.

## Como repetir

```
python busca/indexar.py ajuste
python busca/testar.py
python busca/medir.py ajuste
```
