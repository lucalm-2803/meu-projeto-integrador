# Folha de observação — Laboratório 04

**As quatro perguntas do slide 10, cada uma com a resposta da rota colada.**
Respondidas por escrito, fazem parte da entrega.

**1. A documentação automática mostra os seus dois modelos?**

(x) sim  ( ) não — os nomes dos dois modelos que o `/docs` mostra:
`Caso` e `Decisao`

&nbsp;

**2. Derrube o banco: a rota de saúde acusa em quantos segundos?**

0 s (detectada na primeira consulta, abaixo de 1 segundo). Esse é o número
impresso pelo teste no passo 4 e usado na segunda pergunta da folha.

&nbsp;

**3. Envie uma entrada gigante. O que acontece?**

Um texto de 1 MB recebeu HTTP 200 e a resposta `{"decisao":"atender agora","fonte":"linha de base"}`.
Não é adequado aceitar payloads sem limite num serviço publicado; esta API ainda
não define um tamanho máximo para `texto`.

&nbsp;

**4. Envie um campo com o tipo errado. A mensagem ajuda?**

HTTP 422: `prioridade` — “Input should be a valid integer, unable to parse
string as an integer”. Sim: a mensagem aponta o campo e o tipo esperado.

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Não usei camada de apoio nesta etapa; a API foi implementada no projeto.
