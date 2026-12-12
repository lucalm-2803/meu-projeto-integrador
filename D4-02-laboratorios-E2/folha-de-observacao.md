# Folha de observação — Laboratório 02

**As quatro perguntas do slide 16, cada uma com a saída de comando que a
sustenta.** Respondidas por escrito, fazem parte da entrega.

**1. O banco responde pelo nome do serviço, ou só pelo endereço local?**

O que você usou na `BANCO_URL` dentro do container: o nome do serviço `banco`
(URL `postgresql://postgres:<senha>@banco:5432/projeto`).
(Cuidado com a armadilha da nota do professor: testar de FORA do container
usa outra rota de acesso.)

&nbsp;

**2. Quantos segundos entre o container subir e aceitar conexão?**

aprox. 7 s — (compare o horário do `Started` do banco com a primeira conexão
aceita; os registros do banco mostram quando ele ficou pronto). Valor da rota
gravada: o teste local não registra esses horários.

&nbsp;

**3. Derrube e suba de novo: o dado continua lá?**

(x) sim  ( ) não — a saída do teste local que prova: `a contagem cresceu
(1 → 3)`.

&nbsp;

**4. Agora derrube apagando volumes (`down -v`). E agora?**

( ) continua  (x) sumiu — a saída que prova: `resultado: visita numero 1`
(rota gravada; o teste local não executou `down -v`)

---

**E, se você usou uma das camadas de apoio**, ou a rota gravada da pasta
`gravado/`, registre aqui qual — sem penalidade nenhuma:

Usei o teste local no perfil completo. As respostas 2 e 4 foram completadas
com a rota gravada da pasta `gravado/`.
