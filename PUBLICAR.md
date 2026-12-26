# Como colocar a versão online no ar

Esta branch usa a IA gratuita da Cloudflare quando encontra as duas chaves dela. Sem as chaves, usa o Ollama, como a versão local.

| Parte | Onde roda |
|---|---|
| Tela e busca | Streamlit Community Cloud |
| Resposta e vetor da pergunta | Cloudflare Workers AI: Gemma 4 26B e bge-m3 |
| Perguntas prontas | Gravadas em `resposta/prontas.json`, sem usar IA na hora |

**Custo.** O plano gratuito da Cloudflare dá 10 mil unidades de uso por dia, e passar disso gera erro, não cobrança.
A tela avisa e as perguntas prontas continuam funcionando. Se algum cadastro pedir cartão, pare: a regra do projeto é custo zero.

## Passo a passo

1. Crie a conta na [Cloudflare](https://dash.cloudflare.com/sign-up/workers-and-pages).
2. No painel, abra **Workers AI**, depois **Use REST API** e **Create a Workers AI API Token**. Copie a chave e o **Account ID**.
3. Teste neste computador antes. Crie o arquivo `.streamlit/secrets.toml`, que o Git ignora:

   ```toml
   CLOUDFLARE_ACCOUNT_ID = "cole aqui"
   CLOUDFLARE_API_TOKEN = "cole aqui"
   ```

4. Abra a tela com `python -X utf8 -m streamlit run app.py` e faça uma pergunta livre.
5. No [Streamlit Community Cloud](https://share.streamlit.io), entre com o GitHub e crie um app: este repositório, branch `online-cloudflare`, arquivo `app.py`.
6. Em **Advanced settings**, escolha o Python 3.12 e cole as mesmas duas linhas em **Secrets**.

Nunca escreva a chave em outro arquivo, em uma conversa ou em um commit.

## Dados pessoais

`dados/publico_ajuste.sqlite` traz o texto dos editais sem nomes, CPF, matrícula nem e-mail de servidores.
Ele é feito por `busca/publicar.py`, com uma lista conferida à mão que fica fora do repositório. `busca/testar_publico.py` confere o resultado.

## O que ainda não foi medido

- Se a Cloudflare de verdade aceita o pedido. Os testes usam um servidor falso.
- A qualidade das respostas do Gemma 4. As notas do README são do Qwen local.
- Se os vetores do bge-m3 da Cloudflare combinam com os nossos, feitos no Ollama.

Com a chave no ambiente, `python resposta/medir.py ajuste` responde as 60 perguntas para correção.
