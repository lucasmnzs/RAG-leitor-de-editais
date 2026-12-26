# Teste do computador

Feito em 26/12/2026, com cinco perguntas sobre o Edital 126/2026 do STF. Em cada uma, o modelo recebeu três
páginas escolhidas à mão. Isso testa a máquina e o modelo, **não** a busca. Cinco perguntas não medem qualidade.

| O que | Resultado |
|---|---|
| Placa | RX 580 2048SP, reconhecida pelo Ollama 0.40.26 via Vulkan |
| Modelo | qwen3:4b, 3,9 GB, 100% na placa |
| Leitura | cerca de 155 tokens por segundo |
| Escrita | cerca de 17 tokens por segundo |
| Tempo por resposta | 21 a 30 segundos, com cerca de 3 mil tokens de entrada |
| Respostas certas | 4 de 5 |

**A que ficou incompleta:** "Qual é a multa?". O modelo trouxe os percentuais da página 12 e deixou de fora a fórmula
da página 48, que também tinha recebido.

## O que aprendemos

1. **`qwen3:4b` é a versão que pensa em voz alta.** Em texto livre, gastou a resposta pensando em inglês. Exigir um
   formato fixo (JSON) resolveu. Existe a versão `qwen3:4b-instruct`, ainda não testada.
2. **A RAM vai enchendo.** O Ollama guarda as perguntas anteriores, cerca de 0,5 GB por pergunta neste teste. Em uma
   sequência maior, sobrou só 0,9 GB. Ao descarregar o modelo, a memória volta. O programa precisa controlar isso.
3. **Ler custa mais que escrever.** Cerca de 20 dos 21 a 30 segundos são leitura. Mandar trechos menores que uma
   página deve acelerar.
