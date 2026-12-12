# Folha de observação — Laboratório 01

**As quatro perguntas do slide 33, cada uma com o número que a sustenta.**
Respontidas por escrito, fazem parte da entrega.

**1. Quanto tempo levou a primeira construção? E a segunda?**

Primeira: 11,071 s · Segunda: 2,204 s

A diferença entre as duas é um conceito, não sorte. Qual?

A segunda construção foi muito mais rápida porque as camadas reaproveitaram o cache
das imagens base, dependências e etapas já construídas, em vez de baixá-las e
reinstalar tudo novamente.

&nbsp;

&nbsp;

**2. Qual o tamanho final da imagem, em megabytes?**

(`docker images lab01`)

206 MB

&nbsp;

**3. O que aconteceu quando você alterou uma linha do código?**

Altere uma linha em `src/`, construa de novo e anote o tempo: 1,732 s.
O que NÃO foi refeito nessa construção?

Não foram refeitos o download das bases, a cópia do requirements.txt nem a
instalação das dependências; essas camadas permaneceram em cache.

&nbsp;

&nbsp;

**4. E quando alterou o arquivo de dependências?**

Acrescente uma linha em `requirements.txt` (pode ser `rich`), construa de novo
e anote o tempo: 6,559 s.
O que essa construção refez que a anterior não refez?

A alteração invalidou a camada do requirements.txt e fez o Docker repetir a
camada `RUN` com a instalação pelo pip, baixando e instalando o novo pacote
e suas dependências.

Usarei a rota gravada da pasta `gravado/` deste laboratório. Também concluí a
configuração dos arquivos Docker e adicionei o módulo `src/ams/exemplo.py`.

&nbsp;

---

**E, se você usou uma das camadas de apoio** (o esqueleto ou a solução), ou a
rota gravada da pasta `gravado/`, registre aqui qual — sem penalidade nenhuma;
é informação para o professor, não nota:

&nbsp;
