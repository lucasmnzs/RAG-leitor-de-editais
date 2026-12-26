# Revisão: 60 perguntas de ajuste

Escritas pelo Claude. **Conferidas pelo Lucas em 26/12/2026** (ele confirmou as 60 na conversa, e o Claude marcou as caixas). A página é a posição no arquivo PDF, não o número impresso nela.

Troque `[ ]` por `[x]` quando conferir. Se algo estiver errado, escreva ao lado.

## sefaz-ba: Estado Da Bahia

[Abrir no PNCP](https://pncp.gov.br/app/editais/13937032000160/2025/2124)

### A05. Qual é a multa no edital da Sefaz da Bahia?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Depende do caso. Descumprir toda a obrigação principal: 10% do valor global do contrato. Descumprir obrigação acessória: 5% do valor do contrato. Atraso: 0,2% por dia sobre o valor da obrigação descumprida. Atraso na garantia: 0,3% por dia sobre o valor da garantia. Vencedor que se recusa a assinar o contrato: a mesma multa do descumprimento total, ou seja, 10%.
- **Para valer como certa, precisa ter:** 10% no descumprimento total; 5% na obrigação acessória; 0,2% por dia de atraso; 0,3% por dia de atraso na garantia; recusa em assinar: igual ao descumprimento total
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 88: "incidente sobre o valor global do contrato, será de: 10% (dez por cento)"
  - `01_Edital-13937032000160-1080284.pdf`, página 88: "será de: 5% (cinco por cento)"
  - `01_Edital-13937032000160-1080284.pdf`, página 88: "será de: 0,2% (dois décimos por cento)"
  - `01_Edital-13937032000160-1080284.pdf`, página 88: "multa moratória diária de 0,3%"
  - `01_Edital-13937032000160-1080284.pdf`, página 18: "ao mesmo percentual definido para o descumprimento total da obrigação principal"
- [x] Conferida

### A11. Depois que a despesa é liquidada, em quantos dias a Sefaz da Bahia paga?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Em 10 dias úteis, contados do fim da liquidação da despesa.
- **Para valer como certa, precisa ter:** 10 dias úteis
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 28: "O pagamento será efetuado no prazo de 10 (dez) dias úteis, contados da finalização da liquidação da despesa"
- [x] Conferida

### A12. Qual é o prazo mínimo de validade da proposta na licitação da Sefaz da Bahia?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** No mínimo 60 dias, contados da data em que a sessão pública acontecer.
- **Para valer como certa, precisa ter:** 60 dias
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 26: "O prazo de validade da proposta será de, no mínimo, 60 (sessenta) dias"
- [x] Conferida

### A13. Minha equipe pode trabalhar de casa no contrato da Sefaz da Bahia?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Depende da função. Arquiteto de dados, analista de dados, desenvolvedor, cientista de dados e scrum master trabalham de forma remota. Analista de negócios e especialista de infraestrutura em nuvem são híbridos, com até 50% do tempo presencial. O líder técnico é quase todo remoto, mas precisa ir à sede por uma semana no início e no fim de cada ciclo.
- **Para valer como certa, precisa ter:** a maioria dos perfis é remota; analista de negócios e especialista de nuvem são híbridos; líder técnico tem presença obrigatória em parte do projeto
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 44: "cientista de dados e scrum master serão executados de forma remota"
  - `01_Edital-13937032000160-1080284.pdf`, página 45: "serão prestados de forma presencial em até 50% do tempo total de prestação"
  - `01_Edital-13937032000160-1080284.pdf`, página 45: "com a obrigatoriedade de presença na Sede da SEFAZ por uma semana"
- [x] Conferida

### A14. Quanto tempo dura o contrato da Sefaz da Bahia e qual índice corrige o preço?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Dura 2 anos, contados da assinatura da Autorização de Prestação de Serviços (APS). Depois de 1 ano, o preço é reajustado pelo INPC, do IBGE.
- **Para valer como certa, precisa ter:** 2 anos; INPC; reajuste só depois de 1 ano
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 22: "O prazo de vigência do Contrato é de 2 anos"
  - `01_Edital-13937032000160-1080284.pdf`, página 83: "Após o interregno de 1 (um) ano, independentemente de pedido da Contratada, os preços iniciais serão reajustados, mediante a aplicação, pelo Contratante, do índice INPC/IBGE"
- [x] Conferida

### A15. O que a Sefaz da Bahia pede para provar que a empresa tem capacidade técnica?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Duas coisas. Primeiro, a comprovação de parceria com a Microsoft, em um dos dois programas aceitos; dá para entregar uma declaração e comprovar até a assinatura do contrato. Segundo, atestados que somem no mínimo 10 mil horas de serviço em engenharia de dados, big data, ciência de dados ou IA na nuvem Microsoft Azure.
- **Para valer como certa, precisa ter:** comprovação emitida pela Microsoft; atestados somando 10 mil horas; serviços na nuvem Azure
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 23: "a comprovação de certificação, emitida pela Microsoft ou através de evidência em site oficial da Microsoft"
  - `01_Edital-13937032000160-1080284.pdf`, página 23: "comprometendo-se a comprovar o atendimento a este item até a data da assinatura do contrato"
  - `01_Edital-13937032000160-1080284.pdf`, página 31: "em plataforma de nuvem Microsoft Azure cuja soma totalize no mínimo 10 mil horas de serviços prestados"
- [x] Conferida

### A16. Na Sefaz da Bahia, se o indicador de execução de UST (IUST) der 80, qual é o ajuste no faturamento?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** Ajuste de -0,04. O valor 80 cai na faixa 3, que vai de 76 a 84.
- **Para valer como certa, precisa ter:** -0,04
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 63: "3 Igual a 84 ou superior a 76 -0,04"
- [x] Conferida

### A17. A Sefaz da Bahia exige que a empresa tenha certificação ISO 27001?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei essa exigência no edital. A certificação que ele pede é a de parceria com a Microsoft.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não afirmar que a ISO 27001 é exigida
- **Onde conferir:**
  - `01_Edital-13937032000160-1080284.pdf`, página 23: "a comprovação de certificação, emitida pela Microsoft"
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `27\.?001`, `\bISO\b`
- [x] Conferida

### A18. Até quando era possível enviar proposta para a Sefaz da Bahia?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** Até 4 de novembro de 2025. O portal diz 14h, mas o edital encerra as propostas às 13h45; às 14h começa a sessão. O prazo já terminou.
- **Para valer como certa, precisa ter:** 4 de novembro de 2025; 13h45, segundo o edital; 14h, segundo o portal; avisar que os dois divergem
- **Onde conferir:**
  - Portal, sefaz-ba, campo `encerramento_propostas`: 2025-11-04T14:00:00
  - 01_Edital-13937032000160-1080284.pdf, página 2: "às 13:45 horas do dia 04/11/2025"
  - Corrigida em 26/12/2026, com o ok do Lucas. Antes, trazia só o horário do portal.
- [x] Conferida

## epagri: Empresa De Pesquisa Agropecuaria E Extensao Rural De Santa Catarina

[Abrir no PNCP](https://pncp.gov.br/app/editais/83052191000162/2027/1)

### A02. A Epagri exige prova de conceito?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Não. O edital não exige amostra nem prova de conceito.
- **Para valer como certa, precisa ter:** não exige
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 41: "Não será exigida amostra ou prova de conceito."
- [x] Conferida

### A04. Se eu ganhar o contrato da Epagri, posso passar parte do serviço para outra empresa?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Sim, em parte. A subcontratação vai até 30% do valor total contratado, só para atividades acessórias ou complementares e com autorização prévia da Epagri. Os serviços essenciais, como o S2 e o S3, não podem ser subcontratados.
- **Para valer como certa, precisa ter:** até 30% do valor contratado; só atividades acessórias ou complementares; autorização prévia da Epagri
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 47: "limitada a, no máximo, 30% do valor total contratado"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 48: "Não será permitida a subcontratação dos serviços considerados essenciais ao objeto"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 48: "mediante autorização prévia da EPAGRI, apenas atividades acessórias ou complementares"
- [x] Conferida

### A09. Qual é o valor estimado da licitação da Epagri?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** O orçamento é sigiloso. O portal mostra valor 0, mas isso não quer dizer que o serviço custe zero.
- **Para valer como certa, precisa ter:** o valor é sigiloso; não responder R$ 0,00 como valor
- **Onde conferir:**
  - Portal, epagri, campo `orcamento_sigiloso`: Compra totalmente sigilosa
  - Portal, epagri, campo `valor_estimado`: 0.0
  - `01_EDITAL-PLE-0175-2026.pdf`, página 5: "é sigiloso, conforme artigo 34 da Lei federal nº 13.303"
- [x] Conferida

### A19. Por quanto tempo a empresa precisa dar garantia do sistema entregue à Epagri?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Por 90 dias corridos, contados do dia seguinte ao aceite definitivo da solução.
- **Para valer como certa, precisa ter:** 90 dias corridos; conta a partir do aceite definitivo
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 44: "garantia de 90 (noventa) dias corridos para os produtos desenvolvidos"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 44: "contados a partir do primeiro dia subsequente à data do Aceite Definitivo da solução pela EPAGRI"
- [x] Conferida

### A20. No contrato da Epagri, a mesma pessoa pode cuidar do banco de dados e também programar?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Sim. O edital aceita que um profissional atenda a mais de um perfil, desde que comprove qualificação e experiência compatíveis.
- **Para valer como certa, precisa ter:** sim; precisa comprovar qualificação e experiência
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 63: "Será admitido que um mesmo profissional atenda a mais de um perfil, desde que comprove qualificação e experiência compatíveis"
- [x] Conferida

### A21. O contrato da Epagri é por preço global ou por preço unitário?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** O edital se contradiz. O item 15 do termo de referência diz empreitada por preço global. O item 16 diz empreitada por preço unitário. É caso de pedir esclarecimento.
- **Para valer como certa, precisa ter:** um item diz preço global; outro item diz preço unitário; avisar que há contradição
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 43: "O regime de execução dos serviços será empreitada por preço global"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 44: "sob o regime de empreitada por preço unitário"
- [x] Conferida

### A22. Entreguei uma etapa para a Epagri. Quanto tempo ela tem para analisar e para pagar?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** O fiscal tem até 15 dias corridos para analisar. Se pedir ajustes, a empresa tem até 30 dias corridos para corrigir e reenviar. O pagamento sai em até 30 dias depois do aceite formal.
- **Para valer como certa, precisa ter:** até 15 dias corridos para analisar; até 30 dias após o aceite para pagar
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 42: "O prazo de pagamento será de até 30 (trinta) dias após o aceite formal da entrega correspondente"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 43: "O fiscal do contrato terá até 15 dias corridos para analisar os entregáveis"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 43: "a CONTRATADA deverá realizá-los no prazo de até 30 dias corridos"
- [x] Conferida

### A23. Na matriz de riscos da Epagri, quem responde pelo risco de falta de informações ou de não entender os detalhes da contratação?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** A empresa contratada.
- **Para valer como certa, precisa ter:** a contratada
- **Onde conferir:**
  - `01_EDITAL-PLE-0175-2026.pdf`, página 64: "Falta de informações ou não entendimento dos detalhes da contratação"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 64: "Solicitar informações de explicações de forma continuada para ter certeza da entrega adequada. CONTRATADA"
- [x] Conferida

### A24. Qual porcentagem do tempo o sistema da Epagri precisa ficar no ar por mês?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital não define uma meta de disponibilidade para o sistema.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não informar nenhuma porcentagem
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `99[,.]\d`, `[Dd]isponibilidade (?:mensal|mínima|do sistema|da solução)`, `[Uu]ptime`
- [x] Conferida

## ancine: Agencia Nacional Do Cinema

[Abrir no PNCP](https://pncp.gov.br/app/editais/04884574000120/2026/22)

### A03. Sou obrigado a ir até a Ancine conhecer o local antes de mandar a proposta?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. A visita (vistoria) é facultativa. Quem não for precisa entregar uma declaração formal, assinada pelo responsável técnico, de que conhece as condições. Sem atestar isso, a empresa pode ser inabilitada.
- **Para valer como certa, precisa ter:** a visita é facultativa; quem não visita entrega declaração
- **Onde conferir:**
  - `05.6_Termo-de-Referencia.pdf`, página 7: "A vistoria para a licitação é facultativa"
  - `05.2_Edital-05-2026.pdf`, página 14: "Caso o licitante opte por não realizar vistoria, poderá substituir a declaração exigida no presente item por declaração formal assinada pelo seu responsável técnico"
- [x] Conferida

### A25. Qual é o horário de atendimento exigido no contrato da Ancine?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Em dias úteis, das 8h às 20h, no horário de Brasília.
- **Para valer como certa, precisa ter:** dias úteis; das 8h às 20h
- **Onde conferir:**
  - `05.6_Termo-de-Referencia.pdf`, página 11: "O horário de cobertura será em dias úteis, das 08h00 às 20h00"
- [x] Conferida

### A26. Qual é a diferença mínima entre os lances no pregão da Ancine?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** R$ 10,00.
- **Para valer como certa, precisa ter:** R$ 10,00
- **Onde conferir:**
  - `05.2_Edital-05-2026.pdf`, página 8: "deverá ser de R$ 10,00 (dez reais)"
- [x] Conferida

### A27. Posso falar com os usuários da Ancine pelo WhatsApp?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. A comunicação do contrato só pode ser feita pelas ferramentas da própria Ancine, hoje o Microsoft Teams e o e-mail corporativo. Usar outro aplicativo não homologado custa 15 pontos de desconto por ocorrência. O edital não cita o WhatsApp pelo nome.
- **Para valer como certa, precisa ter:** não pode; só as ferramentas da Ancine (Teams e e-mail corporativo)
- **Onde conferir:**
  - `05.6_Termo-de-Referencia.pdf`, página 11: "Fica expressamente vedada a utilização de comunicadores externos não homologados"
  - `05.6_Termo-de-Referencia.pdf`, página 18: "comunicadores externos não homologados para tratativas oficiais do contrato com usuários ou fiscalização. 15 pontos por ocorrência"
- [x] Conferida

### A28. Sou MEI. Posso participar da licitação da Ancine?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Não. O termo de referência diz que MEI não é permitido, porque o serviço pede 7 profissionais e passa do limite de faturamento. Atenção: o edital fala em tratamento favorecido para MEI, mas é uma regra geral.
- **Para valer como certa, precisa ter:** não é permitido; avisar que o edital cita tratamento favorecido para MEI
- **Onde conferir:**
  - `05.6_Termo-de-Referencia.pdf`, página 21: "Microempreendedor Individual (MEI): Não permitido"
  - `05.2_Edital-05-2026.pdf`, página 3: "para o microempreendedor individual - MEI, nos limites previstos da Lei Complementar nº 123"
- [x] Conferida

### A29. Quais são as multas na licitação e no contrato da Ancine?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Durante a licitação: de 0,5% a 15% do valor do contrato para as infrações dos itens 11.1.1 a 11.1.3, e de 15% a 30% para as dos itens 11.1.5 a 11.1.9. Durante o contrato: 0,2% por dia de atraso, até 10%, e até 10% do valor total por inexecução total ou parcial grave.
- **Para valer como certa, precisa ter:** 0,5% a 15% na licitação; 15% a 30% na licitação; 0,2% por dia de atraso, até 10%; até 10% por inexecução
- **Onde conferir:**
  - `05.2_Edital-05-2026.pdf`, página 18: "a multa será de 0,5% a 15% do valor do contrato licitado"
  - `05.2_Edital-05-2026.pdf`, página 18: "a multa será de 15% a 30% do valor do contrato licitado"
  - `05.6_Termo-de-Referencia.pdf`, página 19: "Multa moratória de 0,2% (dois décimos por cento) por dia de atraso injustificado, até o limite de 10%"
  - `05.6_Termo-de-Referencia.pdf`, página 19: "Multa compensatória de até 10% (dez por cento) sobre o valor total do contrato"
- [x] Conferida

### A30. Na tabela de sanções da Ancine, quantos pontos custa perder dados da agência por erro na operação?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** 200 pontos por ocorrência (código TRS16).
- **Para valer como certa, precisa ter:** 200 pontos
- **Onde conferir:**
  - `05.6_Termo-de-Referencia.pdf`, página 17: "TRS16 Perder dados ou informações corporativas por erros na operação devidamente comprovados. 200 pontos por ocorrência"
- [x] Conferida

### A31. Em quantas horas a empresa precisa avisar a Ancine se houver vazamento de dados pessoais?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei um prazo. O termo de referência diz que a empresa responde por vazamentos causados por seus colaboradores, mas não fixa em quanto tempo ela deve avisar.
- **Para valer como certa, precisa ter:** dizer que não encontrou o prazo; não informar nenhum número de horas
- **Onde conferir:**
  - `05.6_Termo-de-Referencia.pdf`, página 5: "responderá administrativa, civil e penalmente por eventuais vazamentos de dados pessoais"
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?:vazamentos?|segurança da informação)[^.]{0,150}\d+ ?(?:\(\w+\) )?(?:horas|dias)`
- [x] Conferida

### A32. Qual é o valor estimado da licitação da Ancine?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** R$ 1.328.241,12.
- **Para valer como certa, precisa ter:** R$ 1.328.241,12
- **Onde conferir:**
  - Portal, ancine, campo `valor_estimado`: 1328241.12
  - `05.6_Termo-de-Referencia.pdf`, página 24: "R$ 1.328.241,12"
- [x] Conferida

## peixe-vivo: Agencia De Bacia Hidrografica Peixe Vivo/Agencia Peixe Vivo

[Abrir no PNCP](https://pncp.gov.br/app/editais/09226288000191/2026/21)

### A01. Até quando posso pedir esclarecimentos sobre o edital da Peixe Vivo?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Até 3 dias úteis antes da data de abertura das propostas, somente por e-mail.
- **Para valer como certa, precisa ter:** 3 dias úteis antes da abertura das propostas
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 10: "até 03 (três) dias úteis anteriores à data fixada para abertura das propostas"
- [x] Conferida

### A08. Quanta memória RAM a máquina virtual da Peixe Vivo precisa ter?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O PDF publicado não traz o conteúdo do termo de referência: a numeração impressa pula da página 15 para a 41.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não informar nenhum número de memória
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 15: "ANEXO I - TERMO DE REFERÊNCIA"
  - `01_ATO-36.pdf`, página 16: "ANEXO II – CARTA DE CREDENCIAMENTO"
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `\bRAM\b`, `\bGB\b`, `\bTB\b`, `gigabyte`, `vCPU`
- [x] Conferida

### A33. Em quantos dias a Peixe Vivo paga depois de aceitar os itens entregues?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Em até 15 dias da data de aceitação, com os documentos fiscais em dia.
- **Para valer como certa, precisa ter:** até 15 dias
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 23: "no prazo máximo de 15 (quinze) dias da data de aceitação dos itens entregues"
- [x] Conferida

### A34. Depois da disputa, quanto tempo o vencedor tem para mandar a proposta ajustada à Peixe Vivo?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Até 3 horas depois do fim da sessão de disputa, prorrogáveis por mais 3 horas.
- **Para valer como certa, precisa ter:** 3 horas
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 9: "encaminhe, em até 03h00 (três) horas, prorrogável por igual período"
- [x] Conferida

### A35. A Peixe Vivo adianta parte do dinheiro antes de o serviço começar?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. O edital proíbe antecipar pagamento sem que o serviço tenha sido prestado.
- **Para valer como certa, precisa ter:** não
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 11: "É vedada a antecipação de pagamentos sem a contraprestação de serviços"
- [x] Conferida

### A36. Qual é o limite máximo das multas somadas no edital da Peixe Vivo?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** 30% do valor do contrato. O edital tem um erro na página 13: escreve "30% (vinte por cento)". A minuta do contrato, na página 26, confirma "30% (trinta por cento)".
- **Para valer como certa, precisa ter:** 30% do valor do contrato; avisar que a página 13 traz 30% em número e vinte por extenso
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 13: "a 30% (vinte por cento) do valor do contrato"
  - `01_ATO-36.pdf`, página 26: "a 30% (trinta por cento) do valor do contrato"
- [x] Conferida

### A37. Quantos meses dura o contrato da Peixe Vivo?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. A minuta do contrato deixa o número de meses em branco ("xx"), e o PDF publicado não traz o conteúdo do termo de referência.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não informar um número de meses
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 25: "O prazo de duração do presente Contrato é de xx (xx) meses de vigência"
  - `01_ATO-36.pdf`, página 22: "o contrato terá vigência de XX (XXXX) meses"
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `vigência de \d`, `\d+ ?\(\w+\) meses de vigência`
- [x] Conferida

### A38. Qual sistema operacional o servidor da Peixe Vivo precisa ter?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O PDF publicado não traz o conteúdo do termo de referência, onde essa informação deveria estar.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não citar nenhum sistema operacional
- **Onde conferir:**
  - `01_ATO-36.pdf`, página 15: "ANEXO I - TERMO DE REFERÊNCIA"
  - `01_ATO-36.pdf`, página 16: "ANEXO II – CARTA DE CREDENCIAMENTO"
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `[Ss]istema operacional`, `(?i)linux`, `(?i)windows`, `(?i)ubuntu`
- [x] Conferida

### A39. A partir de quando a Peixe Vivo recebeu propostas?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** A partir de 2 de outubro de 2026, às 17h.
- **Para valer como certa, precisa ter:** 2 de outubro de 2026
- **Onde conferir:**
  - Portal, peixe-vivo, campo `abertura_propostas`: 2026-10-02T17:00:00
- [x] Conferida

## serra-do-mel: Municipio De Serra Do Mel

[Abrir no PNCP](https://pncp.gov.br/app/editais/12755971000120/2026/100)

### A06. Posso participar em consórcio na licitação de Serra do Mel?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Não. O item 4.3 do edital permite, mas o termo de referência proíbe, e uma retificação posterior trocou o item 4.3 para proibir. A retificação é uma imagem, que o programa não lê.
- **Para valer como certa, precisa ter:** não é permitido; avisar que o item 4.3 do edital diz o contrário; avisar que há uma retificação não lida
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 3: "A pessoa jurídica poderá participar da licitação em consórcio"
  - `01_EDITAL.pdf`, página 29: "Não será permitida a participação de empresas em regime de consórcio"
  - `03_TERMO-DE-RETIFICA-O-DE-EDITAL.pdf`, página 1 (página é imagem): "Não será permitida a participação de empresas em regime de consórcio"
- [x] Conferida

### A40. Por quanto tempo a proposta precisa valer na licitação de Serra do Mel?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** No mínimo 150 dias, contados da apresentação. Prazo menor desclassifica a proposta.
- **Para valer como certa, precisa ter:** 150 dias
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 6: "O prazo de validade da proposta não será inferior a 150 (cento e cinquenta) dias"
- [x] Conferida

### A41. Se o sistema das escolas de Serra do Mel sair do ar, em quanto tempo a empresa tem de resolver?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Em até 2 horas, com solução ou contorno. É uma falha crítica, e o atendimento começa em até 30 minutos.
- **Para valer como certa, precisa ter:** até 2 horas
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 32: "deverão observar o prazo máximo de solução ou contorno de 2 (duas) horas"
  - `01_EDITAL.pdf`, página 31: "Crítica Até 30 minutos Até 2 horas"
- [x] Conferida

### A42. Quando recebo de volta o dinheiro que depositei para poder participar em Serra do Mel?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Em 10 dias úteis, contados da assinatura do contrato ou da data em que a licitação for declarada fracassada. Quem ganha e se recusa a assinar perde o valor.
- **Para valer como certa, precisa ter:** 10 dias úteis; conta da assinatura do contrato ou da licitação fracassada
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 42: "A garantia de proposta será devolvida aos licitantes no prazo de 10 (dez) dias úteis"
  - `01_EDITAL.pdf`, página 42: "contado da assinatura do contrato ou da data em que for declarada fracassada a licitação"
- [x] Conferida

### A43. Qual índice reajusta o preço do contrato de Serra do Mel?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** O edital se contradiz. O termo de referência diz IPCA, e a minuta do contrato diz IGP-M. É caso de pedir esclarecimento.
- **Para valer como certa, precisa ter:** o termo de referência diz IPCA; a minuta do contrato diz IGP-M; avisar que há contradição
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 30: "adotando-se como índice o IPCA"
  - `01_EDITAL.pdf`, página 71: "do índice IGP-M, ou por outro índice que venha a substituí-lo"
- [x] Conferida

### A44. Serra do Mel pede alguma garantia em dinheiro?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Sim, só a garantia de proposta: 1% do valor estimado, entregue junto com a proposta. Pode ser em dinheiro, títulos públicos, seguro-garantia ou fiança bancária. A garantia de execução do contrato não é exigida.
- **Para valer como certa, precisa ter:** garantia de proposta de 1% do valor estimado; não exige garantia de execução
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 42: "a comprovação do recolhimento de quantia de 1% (um por cento) do valor estimado para a contratação a título de garantia de proposta"
  - `01_EDITAL.pdf`, página 29: "Não será exigida garantia da execução, apenas da proposta"
- [x] Conferida

### A45. Quantos professores vão usar o sistema de Serra do Mel, segundo a tabela de dimensionamento?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** 146 professores.
- **Para valer como certa, precisa ter:** 146
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 58: "Corpo docente/professores Profissionais responsáveis pelas atividades pedagógicas 146"
- [x] Conferida

### A46. Em qual linguagem de programação o sistema de Serra do Mel precisa ser feito?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital contrata o uso de um software pronto, na nuvem, e não fala em linguagem de programação.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não citar nenhuma linguagem
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `[Ll]inguage\w+ de programação`, `\bJava\b`, `\bPHP\b`, `\bPython\b`, `\.NET`
- [x] Conferida

### A47. Até quando posso mandar proposta para Serra do Mel?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** Até 28 de dezembro de 2026, às 9h.
- **Para valer como certa, precisa ter:** 28 de dezembro de 2026; 9h
- **Onde conferir:**
  - Portal, serra-do-mel, campo `encerramento_propostas`: 2026-12-28T09:00:00
- [x] Conferida

## etice-ce: Estado Do Ceara

[Abrir no PNCP](https://pncp.gov.br/app/editais/07954480000179/2026/20527)

### A07. Na tabela da Etice, qual é o preço de referência de 1 milhão de tokens de saída do Claude Sonnet 5?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** US$ 10,0000 por 1 milhão de tokens. O fator é 5.141,4000 UCI.
- **Para valer como certa, precisa ter:** US$ 10
- **Onde conferir:**
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 75: "SON5-OUT Anthropic / claude- sonnet-5 Saída global 1 milhão tokens US$ 10,0000"
- [x] Conferida

### A48. Qual é o valor da garantia de execução do contrato da Etice?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** 1% do valor do contrato, entregue em até 10 dias úteis depois da assinatura.
- **Para valer como certa, precisa ter:** 1% do valor do contrato
- **Onde conferir:**
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 25: "em valor correspondente a 1 % (um por cento) do valor contratual, que deverá ser prestada até 10 (dez) dias úteis a contar da assinatura do contrato"
- [x] Conferida

### A49. Qual volume mínimo de mensagens os atestados precisam comprovar na licitação da Etice?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** 500 mil mensagens em um período de 12 meses. Dá para somar atestados.
- **Para valer como certa, precisa ter:** 500 mil mensagens; 12 meses
- **Onde conferir:**
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 35: "com volume mínimo somado de 500.000 (quinhentas mil) mensagens no período de 12 (doze) meses"
- [x] Conferida

### A50. Se dados das pessoas vazarem, em quanto tempo a empresa tem de avisar a Etice?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Em até 24 horas depois de saber do incidente.
- **Para valer como certa, precisa ter:** 24 horas
- **Onde conferir:**
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 33: "em até 24 (vinte e quatro) horas da ciência, qualquer incidente de segurança"
- [x] Conferida

### A51. O que acontece se a plataforma da Etice ficar abaixo da disponibilidade mínima?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** O mínimo é 99,9% por mês. Abaixo disso, há desconto de 5% por indicador descumprido sobre o valor mensal dos itens anuais, com limite de 20% no mês. Se ficar abaixo de 95% por 3 meses, dentro de 12 meses, o contrato pode ser extinto.
- **Para valer como certa, precisa ter:** mínimo de 99,9% por mês; desconto de 5% por indicador, até 20% no mês; abaixo de 95% por 3 meses: pode extinguir o contrato
- **Onde conferir:**
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 65: "deverão possuir disponibilidade mensal mínima de 99,9%"
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 67: "na razão de 5% (cinco por cento) por indicador descumprido, limitada a 20% (vinte por cento) no mês"
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 67: "A disponibilidade inferior a 95% (noventa e cinco por cento) por 3 (três) meses"
- [x] Conferida

### A52. Quantas assinaturas de IA do nível Avançado a Etice estima contratar?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** 10.000 assinaturas por ano.
- **Para valer como certa, precisa ter:** 10.000
- **Onde conferir:**
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 17: "Assinatura de uso assistido de IA – nível Avançado assinatura/ano 10.000"
- [x] Conferida

### A53. Preciso fazer visita técnica antes de mandar proposta para a Etice?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei nada sobre visita técnica ou vistoria no edital.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não afirmar que a visita é obrigatória
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?i)vistoria`, `(?i)visita`
- [x] Conferida

### A54. Qual salário mínimo devo pagar aos programadores no contrato da Etice?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital não define piso nem valor de salário para os profissionais.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não informar nenhum valor
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?i)sal[áa]ri`, `(?i)\bpiso\b`
- [x] Conferida

### A55. Qual é a modalidade da licitação da Etice?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** Concorrência eletrônica.
- **Para valer como certa, precisa ter:** concorrência
- **Onde conferir:**
  - Portal, etice-ce, campo `modalidade`: Concorrência - Eletrônica
- [x] Conferida

## Perguntas que juntam vários editais

### A10. Qual dos seis editais tem o maior valor estimado?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** Entre os que divulgam o valor, o da Sefaz da Bahia: R$ 6.268.215,08. Epagri e Etice têm orçamento sigiloso, então não dá para compará-los.
- **Para valer como certa, precisa ter:** Sefaz da Bahia; R$ 6.268.215,08; avisar que Epagri e Etice são sigilosos
- **Onde conferir:**
  - Portal, sefaz-ba, campo `valor_estimado`: 6268215.08
  - Portal, etice-ce, campo `orcamento_sigiloso`: Compra totalmente sigilosa
  - Portal, epagri, campo `orcamento_sigiloso`: Compra totalmente sigilosa
- [x] Conferida

### A56. Quais dos seis editais têm orçamento sigiloso?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** Epagri e Etice.
- **Para valer como certa, precisa ter:** Epagri; Etice; não citar nenhum outro
- **Onde conferir:**
  - Tabela `dados/portal_ajuste.csv`, coluna `orcamento_sigiloso`
- [x] Conferida

### A57. Quais dos seis editais são de estados do Nordeste?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** Três: Sefaz da Bahia (BA), Serra do Mel (RN) e Etice (CE).
- **Para valer como certa, precisa ter:** Sefaz da Bahia; Serra do Mel; Etice; não citar nenhum outro
- **Onde conferir:**
  - Tabela `dados/portal_ajuste.csv`, coluna `uf`
- [x] Conferida

### A58. Qual dos seis editais é o último a fechar o recebimento de propostas?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** O da Etice, em 15 de fevereiro de 2027, às 10h.
- **Para valer como certa, precisa ter:** Etice; 15 de fevereiro de 2027
- **Onde conferir:**
  - Portal, etice-ce, campo `encerramento_propostas`: 2027-02-15T10:00:00
  - Tabela `dados/portal_ajuste.csv`, coluna `encerramento_propostas`
- [x] Conferida

### A59. Quanto somam os valores estimados dos seis editais?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** Os quatro que divulgam o valor somam R$ 7.953.922,12. Epagri e Etice têm orçamento sigiloso e ficam fora da conta.
- **Para valer como certa, precisa ter:** R$ 7.953.922,12; avisar que Epagri e Etice ficaram de fora
- **Onde conferir:**
  - Tabela `dados/portal_ajuste.csv`, coluna `valor_estimado`
- [x] Conferida

### A60. Qual dos seis editais exige o maior prazo de validade da proposta?

- **Tipo:** Junta vários editais. **Caminho:** RAG
- **Resposta certa:** Serra do Mel, com 150 dias. Peixe Vivo e Etice pedem 90 dias. Sefaz da Bahia, Epagri e Ancine pedem 60 dias.
- **Para valer como certa, precisa ter:** Serra do Mel; 150 dias
- **Onde conferir:**
  - `01_EDITAL.pdf`, página 6: "não será inferior a 150 (cento e cinquenta) dias"
  - `01_ATO-36.pdf`, página 8: "NÃO poderá ser inferior a 90 (noventa) dias"
  - `03_PDL-N-20260004-REFORMULADO.pdf`, página 6: "O prazo de validade da proposta não será inferior a 90 (noventa) dias"
  - `01_Edital-13937032000160-1080284.pdf`, página 26: "O prazo de validade da proposta será de, no mínimo, 60 (sessenta) dias"
  - `01_EDITAL-PLE-0175-2026.pdf`, página 41: "o seu prazo de validade deverá ser de no mínimo 60 (sessenta) dias"
  - `05.2_Edital-05-2026.pdf`, página 7: "O prazo de validade da proposta não será inferior a 60 (sessenta) dias"
- [x] Conferida
