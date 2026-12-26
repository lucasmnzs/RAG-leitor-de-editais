# Revisão: 40 perguntas de teste

Escritas pelo Claude. **Conferidas pelo Lucas em 26/12/2026** (ele confirmou as 40 na conversa, e o Claude marcou as caixas). A página é a posição no arquivo PDF, não o número impresso nela.

Troque `[ ]` por `[x]` quando conferir. Se algo estiver errado, escreva ao lado.

## receita-pr: Governo Do Parana Secretaria De Estado Da Fazenda

[Abrir no PNCP](https://pncp.gov.br/app/editais/76416890000189/2025/55)

### T01. Qual é o preço máximo por hora de serviço no edital da Fazenda do Paraná?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** R$ 179,26 por hora.
- **Para valer como certa, precisa ter:** R$ 179,26
- **Onde conferir:**
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 1: "considerando o valor unitário de R$ 179,26"
- [x] Conferida

### T02. Qual é o prazo da garantia técnica dos serviços na Fazenda do Paraná?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** 3 meses, contados do aceite dos serviços, mesmo que passe do fim do contrato.
- **Para valer como certa, precisa ter:** 3 meses; contados do aceite
- **Onde conferir:**
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 60: "seu prazo será de 03 (três) meses, a contar da data do aceite dos serviços"
- [x] Conferida

### T03. Se dados pessoais vazarem, em quanto tempo a empresa tem de avisar a Fazenda do Paraná?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Em até 24 horas da ocorrência do incidente.
- **Para valer como certa, precisa ter:** 24 horas
- **Onde conferir:**
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 53: "no prazo de 24 (vinte e quatro) horas da ocorrência de qualquer incidente"
- [x] Conferida

### T04. Como é corrigido o preço do contrato da Fazenda do Paraná?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Pela variação do ICTI em 12 meses. O reajuste não pode passar do que daria pelo IPCA, e a empresa precisa pedir: até 30 dias antes de completar os 12 meses.
- **Para valer como certa, precisa ter:** ICTI; o IPCA é o limite; a empresa precisa pedir o reajuste
- **Onde conferir:**
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 49: "variação do ICTI"
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 50: "O percentual final do reajuste não poderá ultrapassar o percentual de reajuste hipotético obtido por meio da adoção do IPCA"
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 50: "Os reajustes deverão ser precedidos de solicitação do Contratado"
- [x] Conferida

### T05. O contrato da Fazenda do Paraná dura 30 ou 60 meses?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** 30 meses. É o que dizem as condições do pregão e o termo de referência. Na parte do volume de horas, o texto traz "30 (sessenta) meses": o número e o extenso não batem. É caso de pedir esclarecimento.
- **Para valer como certa, precisa ter:** 30 meses; avisar que um trecho traz "30 (sessenta)"
- **Onde conferir:**
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 3: "O contrato terá vigência pelo prazo de 30 (trinta) meses"
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 45: "para o período de 30 (sessenta) meses"
- [x] Conferida

### T06. Se a empresa atrasar 3 entregas no mês, qual é o fator aplicado no pagamento da Fazenda do Paraná (indicador AOQS')?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** 0,9.
- **Para valer como certa, precisa ter:** 0,9
- **Onde conferir:**
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 60: "0 1 1 0,98 2 0,95 3 0,9 4 0,8 5 ou mais 0,7"
- [x] Conferida

### T07. A Fazenda do Paraná exige que a empresa tenha certificação ISO 27001?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei nenhuma menção à ISO 27001 no edital.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não afirmar que é exigida
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `27\.?001`, `ISO ?/?(IEC)? ?\d`
- [x] Conferida

### T08. Vou ter de fazer uma prova de conceito na licitação da Fazenda do Paraná?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei nada sobre prova de conceito no edital.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não afirmar que a prova é obrigatória
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?i)prova\s+de\s+conceito`, `\bPOC\b`
- [x] Conferida

### T09. Quando a Fazenda do Paraná começou a receber propostas?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** Em 22 de outubro de 2025, às 8h.
- **Para valer como certa, precisa ter:** 22 de outubro de 2025; 8h
- **Onde conferir:**
  - Portal, receita-pr, campo `abertura_propostas`: 2025-10-22T08:00:00
- [x] Conferida

## sao-bernardo: Municipio De Sao Bernardo Do Campo

[Abrir no PNCP](https://pncp.gov.br/app/editais/46523239000147/2026/603)

### T10. Em quais dias e horários o suporte tem de funcionar em São Bernardo do Campo?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** De segunda a sexta-feira, das 7h às 18h, exceto feriados. Pode haver atendimento extra em sábados letivos, programado antes.
- **Para valer como certa, precisa ter:** segunda a sexta; 7h às 18h
- **Onde conferir:**
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 37: "de segunda a sexta-feira, das 7h às 18h, exceto feriados"
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 37: "eventualmente necessários em sábados letivos previstos no calendário pedagógico"
- [x] Conferida

### T11. Qual é o valor da garantia do contrato de São Bernardo do Campo?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** 5% do valor anual do contrato, entregue antes da assinatura.
- **Para valer como certa, precisa ter:** 5%; sobre o valor anual
- **Onde conferir:**
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 32: "garantia correspondente a 5% (cinco por cento) do valor anual do contrato"
- [x] Conferida

### T12. Preciso ter ISO 9001 e ISO 20000 ao mesmo tempo para disputar em São Bernardo do Campo?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. Basta uma das duas, ou certificação equivalente. Mas é preciso também comprovar um profissional com ITIL Foundation ou superior, ou equivalente.
- **Para valer como certa, precisa ter:** basta uma das duas; precisa também de profissional com ITIL ou equivalente
- **Onde conferir:**
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 7: "será suficiente a apresentação de uma das certificações previstas nas alíneas "a" ou "b""
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 7: "Comprovação de disponibilidade de profissional com certificação ITIL Foundation ou superior"
- [x] Conferida

### T13. Sou obrigado a conhecer o local antes de mandar proposta para São Bernardo do Campo?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. A vistoria é facultativa, mas o edital recomenda fazer.
- **Para valer como certa, precisa ter:** não é obrigatória
- **Onde conferir:**
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 5: "A realização de vistoria técnica será facultativa às licitantes, porém recomendada"
- [x] Conferida

### T14. Por quantos dias a proposta para São Bernardo do Campo precisa valer?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** O edital se contradiz. O texto principal diz 90 dias, contados da abertura da sessão. O modelo da planilha de preços diz 60 dias. É caso de pedir esclarecimento.
- **Para valer como certa, precisa ter:** o edital diz 90 dias; a planilha de preços diz 60 dias; avisar que há contradição
- **Onde conferir:**
  - `07_PC-1100-2025-PE-277-2026-cto-suporte-tecnico-service-desk-da.pdf`, página 6: "A validade da proposta será de 90 (noventa) dias"
  - `04_ANEXO-VII-Planilha-de-Quantitativos-e-Precos-de-Referencia.pdf`, página 3: "a presente proposta a validade de 60 (sessenta) dias"
- [x] Conferida

### T15. Quanto tempo dura o contrato de São Bernardo do Campo e como o preço é atualizado?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Dura 60 meses. O preço é atualizado em duas partes: a mão de obra por repactuação, seguindo o acordo ou a convenção coletiva, e os demais custos pelo IPCA.
- **Para valer como certa, precisa ter:** 60 meses; mão de obra por repactuação; demais custos pelo IPCA
- **Onde conferir:**
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 13: "O prazo de vigência do contrato será de 60 (sessenta) meses"
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 30: "Para os custos decorrentes de mão de obra, será considerada a data-base do acordo, da convenção coletiva"
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 30: "será aplicado o reajustamento pelo IPCA"
- [x] Conferida

### T16. Em São Bernardo do Campo, qual é o prazo máximo para resolver um chamado de prioridade alta (P2)?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** 6 horas úteis.
- **Para valer como certa, precisa ter:** 6 horas úteis
- **Onde conferir:**
  - `05_ANEXO-II-Especificacoes-Tecnicas-Operacionais.pdf`, página 30: "P2 – Alta S2 Até 6 (seis) horas úteis"
- [x] Conferida

### T17. A empresa precisa ter escritório em São Bernardo do Campo?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital não pede escritório, filial nem sede na cidade.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não afirmar que é obrigatório
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?i)escrit[óo]rio`, `(?i)(filial|sede)\s+(no|em)\s+(munic|são)`, `(?i)base\s+operacional`
- [x] Conferida

### T18. Até quando posso mandar proposta para São Bernardo do Campo?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** Até 7 de janeiro de 2027, às 9h.
- **Para valer como certa, precisa ter:** 7 de janeiro de 2027; 9h
- **Onde conferir:**
  - Portal, sao-bernardo, campo `encerramento_propostas`: 2027-01-07T09:00:00
- [x] Conferida

## banco-central: Banco Central Do Brasil

[Abrir no PNCP](https://pncp.gov.br/app/editais/00038166000105/2026/658)

### T19. Qual é a diferença mínima entre um lance e outro no pregão do Banco Central?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** R$ 5.000,00.
- **Para valer como certa, precisa ter:** R$ 5.000,00
- **Onde conferir:**
  - `01.0_Edital-de-Pregao-Eletronico-Demap-no-46-2026.pdf`, página 10: "deverá ser de R$ 5.000,00 (cinco mil reais)"
- [x] Conferida

### T20. Quanto tempo dura o contrato do Banco Central?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** 4 anos, contados da assinatura. Pode ser prorrogado até o limite de 10 anos.
- **Para valer como certa, precisa ter:** 4 anos
- **Onde conferir:**
  - `01.0_Edital-de-Pregao-Eletronico-Demap-no-46-2026.pdf`, página 28: "O prazo de vigência da contratação é de 4 (quatro) anos"
- [x] Conferida

### T21. Minha equipe pode colocar os dados do Banco Central no ChatGPT para agilizar a análise?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. O edital proíbe usar ferramentas de IA, inclusive assistentes de IA generativa, que processem ou guardem dados internos obtidos no contrato.
- **Para valer como certa, precisa ter:** não pode; o edital proíbe IA com dados internos do contrato
- **Onde conferir:**
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 15: "É vedado à CONTRATADA o uso de ferramentas, plataformas ou sistemas de Inteligência Artificial (IA)"
- [x] Conferida

### T22. O serviço do Banco Central pode ser feito a distância? Em que horário?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Sim. A empresa pode optar pelo trabalho remoto, e a coleta de evidências pode ser remota ou presencial, de comum acordo. O horário é em dias úteis, das 9h às 12h30 e das 14h às 18h30, de Brasília.
- **Para valer como certa, precisa ter:** pode ser remoto; dias úteis, das 9h às 12h30 e das 14h às 18h30
- **Onde conferir:**
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 14: "poderá ser realizada nas modalidades remota e/ou presencial"
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 18: "A CONTRATADA poderá optar pela execução do serviço de forma remota"
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 18: "em dias úteis no horário das 9h00 às 12h30 e das 14h00 às 18h30"
- [x] Conferida

### T23. Em 2027, as duas avaliações do Banco Central serão completas ou parciais?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Parciais, porque 2027 é ano ímpar. Na de resiliência cibernética (CRI Profile), entram só os controles que possam ter mudado ou sido afetados. Na do ambiente SWIFT, a avaliação é diferencial. As completas ficam para os anos pares.
- **Para valer como certa, precisa ter:** parciais nos anos ímpares; vale para as duas avaliações
- **Onde conferir:**
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 9: "Nos anos ímpares (2027, 2029 etc.), a realização da avaliação dos controles que"
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 10: "Nos anos ímpares (2027, 2029 etc.), a realização da avaliação dos controles mandatórios e"
- [x] Conferida

### T24. Qual é a multa máxima se a empresa descumprir os requisitos de segurança da informação e privacidade do Banco Central?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** Até 20% do valor total do contrato.
- **Para valer como certa, precisa ter:** 20%; sobre o valor total do contrato
- **Onde conferir:**
  - `01.1_Anexo-1-Termo-de-Referencia.pdf`, página 28: "Multa de até 20% (vinte por cento) sobre o valor total do Contrato"
- [x] Conferida

### T25. O líder da equipe precisa ter certificação ITIL no contrato do Banco Central?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital lista as certificações aceitas para o líder da equipe, e a ITIL não aparece.
- **Para valer como certa, precisa ter:** dizer que a ITIL não aparece; não afirmar que é exigida
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `\bITIL\b`
- [x] Conferida

### T26. Qual nota o Banco Central tirou na última avaliação de resiliência cibernética?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital traz só a meta do índice, que é de 9,06 ou mais, e não o resultado de avaliações passadas.
- **Para valer como certa, precisa ter:** dizer que não encontrou o resultado; não apresentar 9,06 como nota obtida
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?i)última\s+avaliação`, `(?i)nota\s+(obtida|alcançada|anterior)`
- [x] Conferida

### T27. Qual é o valor estimado da contratação do Banco Central, segundo o portal?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** R$ 1.535.693,60 no portal. A capa do edital em PDF diz "Valor não divulgado".
- **Para valer como certa, precisa ter:** R$ 1.535.693,60
- **Onde conferir:**
  - Portal, banco-central, campo `valor_estimado`: 1535693.6
  - `01.0_Edital-de-Pregao-Eletronico-Demap-no-46-2026.pdf`, página 1: "Valor não divulgado"
- [x] Conferida

## viamao: Viamao Camara Municipal

[Abrir no PNCP](https://pncp.gov.br/app/editais/00550694000130/2026/64)

### T28. Qual é a disponibilidade mínima da plataforma no contrato da Câmara de Viamão?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** 99% ao mês, sem contar as manutenções programadas e avisadas com 48 horas de antecedência.
- **Para valer como certa, precisa ter:** 99% ao mês
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 42: "disponibilidade mínima de 99% ao mês"
- [x] Conferida

### T29. Depois de convocada, em quanto tempo a empresa vencedora tem de assinar o contrato com a Câmara de Viamão?

- **Tipo:** Resposta direta no texto. **Caminho:** RAG
- **Resposta certa:** Em até 3 dias úteis, contados da convocação.
- **Para valer como certa, precisa ter:** 3 dias úteis
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 26: "deverá assinar o Contrato no prazo máximo de 03 (três) dias úteis, contados da convocação"
- [x] Conferida

### T30. Tenho de viajar até Viamão para mostrar a ferramenta funcionando?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. A prova de conceito é feita só de forma remota, por videoconferência, com a tela compartilhada e a sessão gravada.
- **Para valer como certa, precisa ter:** não precisa viajar; a prova é remota, por videoconferência
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 50: "será realizada exclusivamente de forma remota, via plataforma de videoconferência"
- [x] Conferida

### T31. Posso entregar o controle em Excel em vez de um sistema para a Câmara de Viamão?

- **Tipo:** Escrita com outras palavras. **Caminho:** RAG
- **Resposta certa:** Não. O edital não aceita como plataforma uma solução feita só ou principalmente em planilhas. Planilha vale apenas como apoio, para importar, exportar e gerar relatórios.
- **Para valer como certa, precisa ter:** não pode
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 51: "Não será considerada plataforma válida a solução constituída exclusivamente ou predominantemente por"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 51: "arquivos do Microsoft Excel ou de outros programas de planilhas eletrônicas"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 52: "será admitida somente como recurso complementar"
- [x] Conferida

### T32. Quantos atestados de capacidade técnica a Câmara de Viamão exige?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** O edital se contradiz. As regras de habilitação pedem no mínimo 1 atestado, de órgão público ou empresa privada. O termo de referência pede no mínimo 2, só de órgãos públicos. É caso de pedir esclarecimento.
- **Para valer como certa, precisa ter:** a habilitação pede 1 atestado; o termo de referência pede 2, de órgãos públicos; avisar que há contradição
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 20: "no mínimo, 1 (um) Atestado de Capacidade Técnica, emitido por pessoa jurídica de direito público ou privado"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 32: "no mínimo 2 (dois) atestados de capacidade técnica emitidos por pessoas jurídicas de direito público"
- [x] Conferida

### T33. Quais profissionais preciso ter para o contrato da Câmara de Viamão, e como provo que eles trabalham comigo?

- **Tipo:** Resposta em mais de um lugar. **Caminho:** RAG
- **Resposta certa:** Três: um líder de privacidade (EXIN PDPP, IAPP CIPM ou equivalente), um profissional de segurança da informação (ISO/IEC 27001 Implementer ou Lead Implementer) e um advogado com OAB ativa e experiência em LGPD no setor público. O vínculo se prova com carteira de trabalho ou ficha de registro, contrato de prestação de serviços ou, para sócios e dirigentes, o ato constitutivo da empresa.
- **Para valer como certa, precisa ter:** líder de privacidade; profissional de segurança da informação; profissional jurídico com OAB; carteira ou ficha de registro, contrato de serviços ou ato constitutivo
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 31: "01 (um) profissional Líder de Privacidade com EXIN PDPP ou IAPP CIPM (ou equivalente)"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 31: "01 (um) profissional de SI com ISO/IEC 27001 Implementer/Lead Implementer"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 31: "01 (um) profissional jurídico com OAB ativa"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 31: "Cópia da Carteira de Trabalho (CTPS)"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 31: "Contrato de prestação de serviços"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 32: "Ato constitutivo da empresa"
- [x] Conferida

### T34. Em que mês do cronograma de Viamão acontece o simulado de incidentes?

- **Tipo:** Tabela dentro do PDF. **Caminho:** RAG
- **Resposta certa:** No mês 10.
- **Para valer como certa, precisa ter:** mês 10
- **Onde conferir:**
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 49: "Mês 10 Simulado de Incidentes e Validação Final do ROPA"
- [x] Conferida

### T35. Quantas pessoas vão usar a plataforma da Câmara de Viamão?

- **Tipo:** Não está no edital. **Caminho:** RAG
- **Resposta certa:** Não encontrei. O edital fala em servidores e usuários, mas não diz quantos são.
- **Para valer como certa, precisa ter:** dizer que não encontrou; não informar nenhum número
- **Onde conferir:**
  - Procure no PDF inteiro (Ctrl+F). O programa não achou: `(?i)\d+\s*(\(\w+\)\s*)?(usuários|servidores|colaboradores|vereadores)`, `(?i)(número|quantidade|quantitativo)\s+de\s+(usuários|servidores)`
- [x] Conferida

### T36. Qual é a modalidade da licitação da Câmara de Viamão?

- **Tipo:** Campo do portal, um edital. **Caminho:** tabela
- **Resposta certa:** Pregão eletrônico.
- **Para valer como certa, precisa ter:** pregão
- **Onde conferir:**
  - Portal, viamao, campo `modalidade`: Pregão - Eletrônico
- [x] Conferida

## Perguntas que juntam vários editais

### T37. Qual destes quatro editais tem o maior valor estimado: Fazenda do Paraná, São Bernardo do Campo, Banco Central ou Câmara de Viamão?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** São Bernardo do Campo, com R$ 16.198.080,96.
- **Para valer como certa, precisa ter:** São Bernardo do Campo; R$ 16.198.080,96
- **Onde conferir:**
  - Portal, sao-bernardo, campo `valor_estimado`: 16198080.96
- [x] Conferida

### T38. Quanto somam os valores estimados dos editais da Fazenda do Paraná, de São Bernardo do Campo, do Banco Central e da Câmara de Viamão?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** R$ 25.929.463,28.
- **Para valer como certa, precisa ter:** R$ 25.929.463,28
- **Onde conferir:**
  - Tabela `dados/portal_teste.csv`, coluna `valor_estimado`
- [x] Conferida

### T39. Entre Fazenda do Paraná, São Bernardo do Campo, Banco Central e Câmara de Viamão, quais editais são da região Sul?

- **Tipo:** Junta vários editais. **Caminho:** tabela
- **Resposta certa:** Dois: Fazenda do Paraná (PR) e Câmara de Viamão (RS).
- **Para valer como certa, precisa ter:** Fazenda do Paraná; Câmara de Viamão; não citar nenhum outro
- **Onde conferir:**
  - Tabela `dados/portal_teste.csv`, coluna `uf`
- [x] Conferida

### T40. Qual contrato é o mais longo: o da Fazenda do Paraná, o de São Bernardo do Campo, o do Banco Central ou o da Câmara de Viamão?

- **Tipo:** Junta vários editais. **Caminho:** RAG
- **Resposta certa:** O de São Bernardo do Campo, com 60 meses. O do Banco Central dura 4 anos (48 meses), o da Fazenda do Paraná 30 meses e o de Viamão 12 meses.
- **Para valer como certa, precisa ter:** São Bernardo do Campo; 60 meses
- **Onde conferir:**
  - `06_ANEXO-I-TERMO-DE-REFERENCIA.pdf`, página 13: "O prazo de vigência do contrato será de 60 (sessenta) meses"
  - `01.0_Edital-de-Pregao-Eletronico-Demap-no-46-2026.pdf`, página 28: "O prazo de vigência da contratação é de 4 (quatro) anos"
  - `02.0_EDITAL-PE-004-2025-REPR-AJUS-ASSINADO.pdf`, página 3: "O contrato terá vigência pelo prazo de 30 (trinta) meses"
  - `01_Edital-Pregao-Eletronico-no-016-2026.pdf`, página 26: "O prazo de vigência do Contrato será de 12 (doze) meses"
- [x] Conferida
