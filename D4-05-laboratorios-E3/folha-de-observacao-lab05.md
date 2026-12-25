# Folha de observação — Laboratório 05

**As quatro perguntas do slide 28, cada uma com o número que a sustenta.**
Respondidas por escrito, fazem parte da entrega.

**1. Qual é maior: a diferença entre p50 ou entre p95?**

p50: local 6.124,5 ms × api 1.023,0 ms  ·  p95: local 11.727,2 ms × api 25.654,3 ms
A diferença maior está no ( ) p50  (x) p95

&nbsp;

**2. O que aconteceu com a memória da máquina durante a execução?**

Não foi medida nesta execução: os dados vieram da rota gravada e não há
leituras de memória nos arquivos fornecidos. A máquina que produziu as
gravações tinha 64 GB de RAM (Windows 10, i7-12700KF).

&nbsp;

**3. A qualidade das respostas foi distinguível, no seu domínio?**

Na P01, ambas classificam o relato do pedal ainda duro como reclamação; a
resposta local explica o problema após a troca, e a resposta da API menciona
insatisfação com o serviço. Este exemplo mostra concordância nessa pergunta,
mas vinte medições de latência não permitem concluir que uma origem tenha
melhor qualidade geral.

&nbsp;

**4. Com que premissa de concorrência você mediu?**

(x) uma chamada por vez  ( ) várias: ______
(Esta é a seção 4 do seu PROTOCOLO.md. Um número de latência sem premissa de
concorrência não significa nada.)

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Usei a rota gravada com `respostas-gravadas.json`, alternando as gravações
`local` e `api`. As latências são da máquina que produziu os dados, não desta
máquina; não fiz chamadas ao modelo remoto nem medi memória local.
