# Detalhamento: leitor de editais com citação

Escrito em 26/12/2026 e revisto no mesmo dia, com tabela, filtro por versão, cache e roteamento. O computador já foi
testado. A qualidade das respostas ainda não foi medida.

## 1. O problema

Uma empresa recebe um edital e precisa decidir se vale participar. A resposta está espalhada por dezenas
de páginas: prazo, valor, exigências, multas e garantias.

- **Quem usa:** analista comercial ou de licitações.
- **O que entrega ao programa:** o PDF do edital e uma pergunta.
- **O que recebe:** a resposta, o trecho original e a página. Ou o aviso de que não encontrou.

**A ideia central:** RAG é buscar trechos de um texto e pedir que o modelo responda com base neles. Nem toda pergunta
precisa disso. O projeto mostra também **quando o RAG é a escolha errada**, e mede a diferença.

O programa apoia a leitura. Ele não dá parecer jurídico nem decide pela empresa.

## 2. O que os editais reais mostraram

Baixei editais publicados no DF em dezembro de 2026, pelo portal público PNCP, sem cadastro.

| O que vi | O que isso muda no projeto |
|---|---|
| Os cinco editais principais têm de 34 a 96 páginas | Não dá para mandar tudo ao modelo: é preciso buscar antes |
| Quase todas as páginas têm texto que se copia | A primeira versão não precisa ler imagem |
| Algumas páginas vieram quase vazias | O programa precisa avisar quais páginas não leu |
| Há tabelas e fórmulas que saem embaralhadas | Tabela é um tipo de pergunta à parte na prova |
| O PDF traz nomes de quem assinou | Não republicar os PDFs: guardar só o link e uma impressão digital do arquivo |

### A armadilha que explica o projeto

Pergunta: **"Qual é a multa?"**, no Edital 126/2026 do STF.

- A página 12 fala do **licitante**, durante a disputa: 5%, 15% ou 30%, conforme a infração.
- A página 48 fala do **contrato**, depois de assinado: a multa sai de uma fórmula.

Responder só "5%" traria uma citação verdadeira e uma resposta enganosa. O programa precisa mostrar os dois
casos ou perguntar de qual se trata. **Ter citação não basta: é preciso medir se a resposta está completa.**

## 3. Como funciona, passo a passo

**Preparação, uma vez por edital**

1. **Guardar os campos do portal** em uma tabela SQLite: órgão, estado, modalidade, data de abertura e valor estimado.
2. **Registrar a versão.** Cada arquivo tem edital, data de publicação, impressão digital e situação: vale ou foi
   substituído. Uma retificação pode trocar o edital inteiro ou só um item. No segundo caso, os dois arquivos valem juntos.
3. **Ler o PDF** página por página, guardando o número de cada uma e marcando o que não foi lido.
4. **Cortar em trechos** pelas cláusulas (13.4, 13.5), e não por tamanho fixo. Assim a regra não é partida ao meio.
5. **Criar dois índices.** Um acha palavras exatas, como "SICAF" ou "13.4". O outro acha por sentido:
   "posso entrar com outra empresa?" precisa chegar em "consórcio".

**A cada pergunta, o roteamento escolhe o caminho**

Roteamento é decidir quem responde. Aqui são regras simples, escritas em código, sem IA.

| A pergunta | Caminho | Exemplo |
|---|---|---|
| Pede um campo do portal | Tabela | Qual é o valor estimado? |
| Compara ou conta editais por esses campos | Tabela | Qual edital tem o maior valor? |
| Pede regra, exigência ou explicação | RAG | Posso subcontratar? |
| Deixa dúvida | RAG | É o caminho que mostra o trecho e a página |

**Caminho da tabela:** uma consulta pronta busca o campo e mostra o link do portal. Não usa IA. Dois cuidados:

- **Portal e PDF podem divergir.** Na Enap, que ficou na reserva, o portal traz R$ 841.285,34 e o PDF, R$ 10.095.424,38. O valor escrito no
  PDF também vai para a tabela, conferido à mão. Se os dois forem diferentes, o programa mostra ambos e avisa.
- **Zero pode não ser zero.** Na Etice e na Epagri, o portal traz valor 0 e o edital diz que o orçamento é sigiloso.
  O programa deve responder "sigiloso", e não "R$ 0,00".

**Caminho do RAG**

1. **Filtrar** pelo edital certo e pela versão que vale, antes de buscar.
2. **Buscar** nos dois índices e juntar os resultados.
3. **Reordenar:** um segundo modelo lê a pergunta com cada trecho e põe os melhores no topo.
4. **Ver o cache.** Se a mesma pergunta já foi respondida nas mesmas condições, mostrar a resposta guardada.
5. **Responder:** o modelo recebe só esses trechos e diz qual usou em cada afirmação.
6. **Conferir, com código comum:** o trecho citado existe? Os números da resposta aparecem nele? Se não, a
   resposta não é mostrada como certa.
7. **Mostrar** a resposta, o trecho, a página e o aviso de páginas não lidas.

O passo 6 pega citação inventada e número trocado. Ele **não** pega resposta incompleta, como a da multa.
Quem mede isso é a prova da seção 5.

**O aviso de página não lida.** A retificação de Serra do Mel é uma imagem e proíbe consórcio. O item 4.3 do edital,
em texto, permite. Toda resposta sobre esse edital precisa avisar que existe uma retificação que o programa não leu.

**Como o cache evita resposta velha.** Cache é guardar uma resposta para não refazer o trabalho. A resposta só é
reaproveitada se tudo isto for igual: pergunta, edital, versão, prompt (a instrução dada ao modelo), modelo e trechos.
Mudou um, o programa responde de novo. Como a chave inclui os trechos, a busca sempre roda; o cache poupa só a escrita
da resposta, que é a parte lenta.

## 4. Ferramentas, todas gratuitas

| Função | Ferramenta | Observação |
|---|---|---|
| Editais | API pública do PNCP | Testada; uma parte das buscas falhou e precisará de nova tentativa |
| Ler o PDF | PyMuPDF | Usado na etapa 1. A leitura de tabelas ainda será testada |
| Campos do portal, versões e cache | SQLite | Um arquivo só, sem servidor; já vem com o Python |
| Roteamento | Regras em Python | Sem modelo: dá para ler e explicar cada decisão |
| Guardar e buscar trechos | SQLite e NumPy | Bastam para poucos editais, sem servidor |
| Busca por sentido | bge-m3, no Ollama | 1,2 GB, licença MIT |
| Reordenar | bge-reranker-v2-m3 | Licença Apache 2.0, no processador |
| Responder | qwen3:4b, no Ollama | 2,5 GB, licença Apache 2.0; comparar com a versão instruct |
| Tela | Streamlit | Você já usa |

**Teste do computador:** feito em 26/12/2026. A RX 580 roda o qwen3:4b inteiro na placa, com 21 a 30 segundos por
resposta. Os detalhes e os cuidados estão em [teste-do-computador](teste-do-computador/README.md).

**Por que não usar um banco vetorial dedicado:** ele serve para procurar rápido entre milhões de trechos. Aqui são cerca
de 800 páginas. Se cada uma virar 5 trechos, são uns 4 mil, que ocupam perto de 16 MB de memória. O NumPy compara a
pergunta com todos, sem atalho e sem perder resultado. Um banco dedicado traria mais um programa para instalar e
explicar, sem ganho visível. Esses números são estimativa; o tempo real será medido na etapa 3. Eu mudaria de ideia se
a busca passasse a pesar no tempo total ou se os editais virassem milhares.

**Por que não usar LangChain agora:** ele aparece em 21% das vagas do guia que consultei, mas esconde
justamente as etapas que você vai precisar explicar. O LangGraph entra no projeto 3.

## 5. A prova, que é o seu diferencial

Já existe um RAG de editais no GitHub com muitas funções. Mais funções não vão diferenciar o seu. **O que
diferencia é mostrar, com método, quanto ele acerta, onde erra e quando nem deveria ser usado.**

**Divisão das 100 perguntas, aprovada pelo Lucas em 26/12/2026.**

| Tipo | Antes | Agora | Ajuste | Teste final | Exemplo |
|---|---|---|---|---|---|
| Resposta direta no texto | 30 | 20 | 12 | 8 | Qual é o prazo para pedir esclarecimento? |
| Escrita com outras palavras | 20 | 15 | 9 | 6 | Posso entrar junto com outra empresa? |
| Resposta em mais de um lugar | 20 | 20 | 12 | 8 | Qual é a multa? |
| Tabela dentro do PDF | 10 | 10 | 6 | 4 | Qual a quantidade do item 3? |
| Não está no edital | 20 | 15 | 9 | 6 | O certo é dizer "não encontrei" |
| Campo do portal, um edital | 0 | 10 | 6 | 4 | Qual é o valor estimado? |
| Junta vários editais | 0 | 10 | 6 | 4 | Qual edital tem o maior valor? |
| **Total** | **100** | **100** | **60** | **40** | |

Nos dois tipos novos quem responde é a tabela, então são 20 perguntas para ela e 80 para o RAG. "Qual é o valor?"
saiu de "resposta direta" porque o portal já entrega esse dado. As que juntam vários editais usam só os do próprio
grupo: as de ajuste olham os 6, e as do teste olham os 4. Misturar vazaria o teste final. Cada edital fica com 9
perguntas só dele, e as outras 10 juntam vários.

**Cinco medidas separadas:**

1. **Roteamento:** quantas vezes escolheu o caminho errado? O gabarito diz o caminho certo de cada pergunta. Os dois
   erros contam separados: mandar para a tabela o que era do texto, e o contrário.
2. **Busca:** o trecho certo chegou ao modelo?
3. **Resposta:** está correta e completa?
4. **Citação:** o trecho sustenta o que foi dito?
5. **Recusa:** disse "não encontrei" quando devia, e só quando devia?

Separar as medidas mostra **onde** o erro nasceu. É uma pergunta de entrevista citada na própria lista.

**Duas comparações:**

- **Como buscar:** só palavras, só sentido, as duas juntas, e as duas com reordenação. Se a reordenação não ajudar, ela
  sai, e isso também é um resultado.
- **"RAG para tudo" contra "tabela + RAG":** as mesmas perguntas nos dois, medindo acerto e tempo. Alguns campos do
  portal podem não estar no PDF, e aí o RAG perderia por falta do dado. Essas perguntas aparecem em separado.

**Custo:** em dinheiro é zero. O que se registra por pergunta é o tempo de resposta e o texto processado, em tokens
(pedaços de palavra) lidos e escritos.

**Cuidados de estatística:**

- Seis editais para ajustar e quatro guardados para o teste final. A divisão é **por edital**, porque perguntas
  do mesmo documento se parecem. Dividir por pergunta deixaria a nota otimista.
- Toda nota sai com margem de erro. Com 40 perguntas finais, acertar 36 (90%) dá algo entre 77% e 96%, e a
  margem real tende a ser maior, porque são só quatro editais.
- No teste final há só 4 a 8 perguntas por tipo. A nota por tipo mostra exemplos de erro, não uma taxa confiável.
- **O cache fica desligado na avaliação.** Ligado, ele repetiria respostas e faria o tempo parecer menor.
- Você confere o gabarito. Eu posso propor as perguntas, mas a resposta certa precisa do seu olhar.

## 6. O que fica fora da primeira versão

- Ler página escaneada como imagem. O programa avisa que não leu.
- Comparar vários editais pelo texto, como "quais permitem consórcio?". Pelos campos do portal, entra.
- Escolher entre vários modelos de IA. O roteamento só decide entre tabela e RAG.
- Cache por perguntas parecidas. Só vale pergunta igual, para não servir a resposta de outra.
- Banco vetorial dedicado, pelo motivo da seção 4.
- Acompanhar editais novos.
- Dar nota de "vale ou não vale participar".
- Equipe de agentes, bloqueio automático no GitHub e MCP, que são os projetos 3, 2 e 5.

## 7. Etapas

| Etapa | O que fica pronto | Só avança se |
|---|---|---|
| 0. Teste do computador | Modelo rodando na sua máquina | A velocidade for aceitável para você |
| 1. Editais | 10 editais escolhidos e lidos por página | O texto extraído bater com o PDF |
| 2. Prova | 100 perguntas com gabarito e o caminho certo de cada uma | Você tiver conferido todas |
| 3. Busca | Filtro por versão e as quatro formas de buscar comparadas | Soubermos qual acha mais trechos certos |
| 4. Tabela e roteamento | Campos do portal conferidos e regras de escolha | Divergência com o PDF gerar aviso e o erro de caminho estiver medido |
| 5. Resposta | Resposta com citação, conferência, avisos e cache | Citação inventada for barrada e o cache não servir resposta velha |
| 6. Teste final | Nota nos quatro editais guardados e "RAG para tudo" contra "tabela + RAG" | Rodar uma vez, sem ajustar depois |
| 7. Apresentação | Tela, README, vídeo curto e texto do site | Outra pessoa conseguir rodar |

A prova vem **antes** da busca de propósito: se ela viesse depois, a gente acabaria escrevendo perguntas que
o programa já sabe responder.

**Versão pública:** o site gratuito mostra perguntas com respostas já gravadas, com aviso claro disso. Ao vivo,
roda no seu computador.

## 8. Como contar em uma entrevista

> "Construí um leitor de editais que cita a página de cada resposta. Medi a busca separada da resposta, em
> editais que o sistema nunca tinha visto, e sei dizer em que tipo de pergunta ele falha. Também
> medi quando uma consulta a uma tabela resolve melhor do que a IA."

Os números entram quando existirem. **Resultado: não medido ainda.**

## 9. Decisões aprovadas em 26/12/2026

1. **Tema:** editais de licitação.
2. **Tipo de edital:** serviços de tecnologia, dados e consultoria.
3. **Tamanho da prova:** 10 editais e 100 perguntas.
4. **Mudanças no desenho:** tabela para os campos do portal, filtro por versão, cache simples e roteamento por regras.
5. **Divisão das 100 perguntas:** a da seção 5, com 60 para ajuste e 40 para o teste final.
6. **Editais:** os 10 de [editais.csv](dados/editais.csv). O da Epagri entrou no lugar do de Goiás, que tinha texto estragado.
