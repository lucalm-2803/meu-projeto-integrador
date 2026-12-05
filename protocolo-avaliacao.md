# Protocolo de avaliação do projeto

**Projeto:** AMS — Assistente de Manutencao Segura · **Autor:** Luciano Mendes Almeida e assistente de IA

Este documento declara, antes de qualquer resultado, como este projeto sera julgado. Ele orienta a entrega final da D3, o Contrato de Entrada da D4 e as decisoes futuras de melhoria.

## 1. Métrica primária

A metrica primaria e a taxa de acerto da decisao: o numero de casos em que a acao devolvida pelo agente coincide com a acao rotulada em `acao_correta`, dividido pelo numero total de casos avaliados. Formula: `acertos / casos`. A unidade e uma proporcao de 0 a 1, reportada tambem em pontos percentuais. E calculada sobre os casos pareados do conjunto descrito no item 4. Sucesso: nao considerar uma variante aprovada apenas por acuracia superior em amostra pequena; exigir melhoria relevante e intervalo da diferenca que nao inclua o zero.

A medida operacional de acerto nao substitui a metrica primaria de negocio do `agent-spec.md`, que acompanha ordens reabertas em ate 30 dias. O acerto rotulado mede o comportamento da decisao em casos conhecidos; retrabalho em producao exige acompanhamento por ordens reais.

## 2. Métricas secundárias

- **Custo por caso:** custo monetario estimado da avaliacao, calculado pela soma dos tokens de entrada e saida multiplicados pelos precos vigentes do provedor, acrescida de chamadas externas aplicaveis. Unidade: R$/caso. Ate existir integracao com medicao real, o projeto registra provedor, modelo, quantidade de tokens e preco usado.
- **Latencia:** tempo entre receber a ordem de manutencao e emitir o parecer. Reportar p50 e p95 sobre todas as invocacoes do conjunto, nunca apenas a media. A AO1 mediu a execucao local da decisao em microssegundos: variante A p50 = 2,1 us e p95 = 4,3 us; variante B p50 = 1,5 us e p95 = 4,5 us. Esses numeros sao custo de CPU das funcoes, nao SLA de ponta a ponta de um modelo ou API.
- **Qualidade especifica do dominio:** sensibilidade para `parar_para_manutencao`, isto e, casos realmente classificados como parada que o agente identifica como parada. E uma medida separada para evitar que acertos em classes menos arriscadas escondam falhas de seguranca.

## 3. Unidade experimental e não determinismo — SEÇÃO OBRIGATÓRIA

- **A unidade experimental e o caso de teste.** Repeticoes da mesma entrada sao combinadas numa metrica por caso antes de qualquer teste.
- **Como as repeticoes sao combinadas** — media ou maioria — e quantas execucoes por caso, com temperatura e semente declaradas.
- **Pseudorreplicação e falha fatal**: declarar 60 casos × 5 execucoes como 300 observacoes infla os graus de liberdade e valida melhorias que sao ruido.

Um caso e uma linha de `casos-ams-60.csv` ou uma ordem sintetica/rotulada equivalente com sensores, tipo de maquina, manutencao anterior e acao correta. Casos da mesma maquina ou com desfecho compartilhado nao sao independentes sem agrupamento; na ampliacao da D7, registros derivados da mesma maquina/incidente devem ser agrupados antes do teste.

Cada variante foi executada uma vez por caso na comparacao atual. As funcoes Python sao deterministicas, portanto temperatura e semente do gerador nao se aplicam ao algoritmo e sao declaradas como nao aplicaveis. Sem repeticoes aleatorias, nao se combinam execucoes por maioria ou media nesta entrega. Se o modelo ou a variante passar a ser probabilistico, cada caso tera pelo menos tres execucoes, temperatura fixa declarada e semente registrada, e o resultado sera combinado por maioria, com empate registrado como erro.

## 4. Conjunto de avaliação

O conjunto atual tem 60 casos rotulados em `ao1/casos-ams-60.csv`; o vetor pareado de acertos esta em `ao1/acertos.csv` e foi disponibilizado na raiz como `acertos.csv`. Os casos vieram do arquivo produzido para a AO1 da D3, com 9 variaveis e rotulos de acao em `acao_correta`; a AO1 confirmou 60 linhas sem valores faltantes, mas nao constitui ordens reais acompanhadas por 30 dias.

Na D7, o conjunto sera ampliado para pelo menos 300 casos pareados ou para o tamanho requerido pelo poder calculado no item 6, preservando variedade de maquina, faixa de sensores e os tres tipos de acao. Serao retirados casos duplicados e casos derivados da mesma maquina/incidente ou da mesma janela compartilhada. O conjunto de espera sera separado por periodo, maquina ou lote antes da experimentacao final e ficara bloqueado para leitura ate que prompt, regras e criterio de parada estejam congelados.

Nenhum ajuste da variante B consultou o conjunto de espera nesta entrega. Nenhum ajuste sera feito olhando o conjunto de teste depois da separacao; quando o conjunto de espera existir, ele sera usado apenas para confirmacao final.

## 5. Procedimento de comparação

Comparacao pareada: as duas variantes recebem os mesmos 60 casos na mesma ordem. A diferenca por caso e `acerto_da_variante_b - acerto_da_variante_a`, em valores -1, 0 ou 1. A tabela conta ambos acertam, somente A, somente B e ambos erram.

O teste sera binomial exato quando houver menos de 25 pares discordantes e qui-quadrado aproximado de McNemar acima desse limiar. Significancia bilateral: 5%. Nesta amostra houve 8 pares discordantes, 6 favoraveis a B e 2 favoraveis a A, portanto o teste correto foi o binomial exato; p = 0,2891.

O tamanho de efeito sera reportado em pontos percentuais, junto da estimativa da diferenca B menos A. O intervalo sera o da diferenca por reamostragem, com 10.000 sorteios, nivel de 95% e semente 20260901; nesta amostra, a diferenca observada foi -6,67 pontos percentuais e o intervalo foi [-16,67; +1,67]. Dois intervalos separados nao serao usados para decidir superioridade.

## 6. Tamanho de amostra necessário

A melhoria minima de interesse foi definida como +5 pontos percentuais de acerto. Usando o kit `casos_para_diferenca`, com taxa base igual ao resultado observado de A (47/60 = 78,33%), poder de 80%, significancia bilateral de 5% e correlacao 0,70, o desenho pareado exige 300 casos pareados. O desenho nao pareado exige 972 casos por variante, ou 1944 avaliacoes no total. Com 60 casos pareados, o poder aproximado para detectar +5 pontos percentuais e 23,56%; por isso o conjunto atual sustenta, no maximo, uma estimativa incerta e nao uma decisao operacional para essa melhoria.

O conjunto de 60 casos e insuficiente para caracterizar o tamanho minimo de +5 pontos com confianca adequada. A ampliacao da D7 deve mirar pelo menos 300 casos pareados e revisar o calculo com a taxa base observada no conjunto congelado.

## 7. Critério de decisão

A variante nova substitui a atual apenas se o intervalo de 95% da diferenca B menos A estiver totalmente positivo, o custo por caso nao aumentar o orcamento estabelecido e a sensibilidade para parada nao diminuir. Se o intervalo incluir zero, a decisao sera nao trocar e ampliar o conjunto; nao se interpretara ausencia de significancia como prova de igualdade.

Frase de conclusao desta comparacao: "Na variante de linha de base B menos A, a diferenca observada foi -6,67 pontos percentuais de acerto, com intervalo de 95% da diferenca [-16,67; +1,67] por reamostragem sobre 60 casos pareados obtidos de `casos-ams-60.csv`, com semente 20260901 e teste binomial exato bilateral (p = 0,2891); o intervalo inclui zero, entao a amostra nao permite trocar de versao nem afirmar superioridade, e a ampliacao do conjunto para decisao de +5 pontos deve ser planejada."

## 8. Riscos de medição conhecidos

- **Variantes diferentes por poucos pontos:** os resultados sao incertos em 60 casos; uma melhoria real menor que o ruido pode parecer positiva ou negativa por acaso. Resposta: nao trocar se o intervalo inclui zero e ampliar o conjunto conforme o item 6.
- **Vazamento de conjunto de teste:** ajustar regras ou prompts olhando o teste invalida a estimativa. Resposta: congelar prompt, regras e pre-processamento antes de abrir o conjunto de espera; manter o acertos.csv fora do ajuste.
- **Comparacoes multiplas:** testar muitas variantes e escolher a melhor fabrica vencedores por acaso. Resposta: comparar apenas A e B nesta entrega e corrigir por mult comparacoes se houver novas variantes.
- **Pseudorreplicacao:** repetir a mesma entrada nao cria novos casos. Resposta: o teste usa 60 casos pareados, nunca 60 × execucoes.
- **Latencia por media:** a media pode esconder caudas lentas. Resposta: reportar p50/p95 e nao usar media como SLA.
- **Dependencia entre casos:** maquinas ou incidentes repetidos podem produzir casos correlacionados. Resposta: agrupar ou retirar duplicatas derivadas da mesma unidade na D7.
- **Rotulagem e causalidade:** o rotulo representa a melhor decisao conhecida no conjunto, mas nao garante desfecho real; o conjunto nao acompanha retrabalho por 30 dias. Resposta: nao afirmar causalidade nem substituir a metrica de retrabalho antes da coleta operacional.
- **Nao determinismo do modelo:** a comparacao atual usa funcoes Python deterministicas; um modelo probabilistico pode variar por temperatura e semente. Resposta: declarar temperatura/semente e combinar execucoes por caso por maioria.
