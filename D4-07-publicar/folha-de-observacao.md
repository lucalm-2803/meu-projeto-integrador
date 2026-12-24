# Folha de observação — Laboratório 06

**As quatro perguntas do slide 22, cada uma com a saída ou o tempo que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

**1. Quanto tempo levou do envio até a primeira resposta?**

**2 min 29 s** — do pedido de deploy às 21:19:30 GMT-3 até a primeira
verificação pública de `/health` com HTTP 200 às 21:21:59 GMT-3.

&nbsp;

**2. Deixe parado e volte: quanto demorou para acordar?**

**26,57 s** — após 16 minutos sem requisições, `/health` respondeu HTTP 200.
Instância gratuita do Render; o tempo foi medido no cliente com `curl`.

&nbsp;

**3. O que aparece no registro de saída quando algo falha?**

No primeiro deploy, o serviço foi criado como Static Site em vez de Web
Service. O registro do Render mostrou:

```text
==> Empty build command; skipping build
==> Publish directory build does not exist!
==> Build failed 😞
```

O registro identificou a etapa e a causa; a resposta vista pelo cliente não
explicaria que o provedor estava procurando uma pasta `build`. Quem publica
não controla a infraestrutura do provedor, então os registros de build e de
execução são a evidência direta para diagnosticar a falha.

&nbsp;

**4. A rota de saúde acusa o banco, agora que ele está longe?**

(x) acusa  ( ) não — `{"pronto":false,"detalhe":{"api":"ok","banco":"falhou"}}`.
Não foi configurada uma base remota; `BANCO_URL` deve ser definida em
Render > Environment, sem alterar o código.

&nbsp;

**A URL registrada na entrega:**
https://meu-projeto-integrador-api.onrender.com/health
(testada sem autenticação: (x) responde  ( ) não responde; HTTP 200)

&nbsp;

---

**E, se você usou uma das camadas de apoio**, ou o roteiro 2 (túnel),
registre aqui qual — sem penalidade nenhuma:

Roteiro 1 — Render, Web Service Docker no plano gratuito. O endpoint de
decisão também foi testado sem autenticação: `POST /decidir` com prioridade 2
retornou HTTP 200 e `{"decisao":"atender agora","fonte":"linha de base"}`.
