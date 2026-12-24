# Projeção de custo — AMS

Esta é uma projeção para a carga planejada, não uma fatura observada. Os preços
foram extraídos da `TABELA-DE-PRECOS.pdf` do pacote N2 (compilada em
02/09/2026); o preço de API usa gpt-4.1 mini como referência didática, não como
cotação do Gemini configurado no projeto.

## O que o sistema faz e carga estimada

A API pública atual aplica uma linha de base determinística às ordens de
serviço; a conta abaixo projeta o agente planejado, que pode usar modelo,
PostgreSQL, armazenamento de objetos, automação e rastros.

**Premissas:** 1.000 usuários ativos, uma pergunta por usuário/dia, quatro
chamadas internas por pergunta, 2.000 tokens de entrada e 500 de saída por
chamada, 30 dias por mês. São valores de planejamento da ficha da disciplina,
não telemetria do serviço. Isso resulta em 4.000 chamadas/dia, 120.000/mês,
240 milhões de tokens de entrada e 60 milhões de saída por mês. Estimo 0,37 GB
de registros ao fim de um ano e 1,2 GB de tráfego mensal; ambos são estimativas,
não medições.

## Cenário A — camadas gratuitas

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---|---:|
| Modelo por API, cota gratuita | Até 16 chamadas/dia, a 2.500 tokens/chamada | US$ 0 dentro da cota (tabela, 02/09/2026) | US$ 0 |
| Banco gerenciado | 0 GB; não usado na arquitetura atual | Não aplicável | US$ 0 |
| Armazenamento de objetos | 0 GB; não usado na arquitetura atual | Não aplicável | US$ 0 |
| Publicação da API | 750 h/mês, Render Free | US$ 0 (observado em 23/12/2026) | US$ 0 |

Este cenário não suporta a carga projetada: a cota de 40 mil tokens/dia
permite cerca de 16 chamadas de 2.500 tokens; as chamadas seguintes podem
receber erro de limite, interrompendo as respostas.

## Cenário B — API paga

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---|---:|
| Modelo, tokens de entrada | 240 milhões | US$ 0,40/milhão, gpt-4.1 mini (abr/2026) | US$ 96,00 |
| Modelo, tokens de saída | 60 milhões | US$ 1,60/milhão, gpt-4.1 mini (abr/2026) | US$ 96,00 |
| Banco gerenciado | 0 GB; não usado na arquitetura atual | Não aplicável | US$ 0 |
| Armazenamento de objetos | 0 GB; não usado na arquitetura atual | Não aplicável | US$ 0 |
| Tráfego de saída | 1,2 GB/mês, estimativa | US$ 0,09/GB (2026) | US$ 0,11 |
| Publicação da API | 750 h/mês, Render Free | US$ 0 (observado em 23/12/2026) | US$ 0 |

**Total estimado: US$ 192,11/mês.** O cálculo do modelo é
120.000 × (2.000 × US$ 0,40/M + 500 × US$ 1,60/M). Não é preço cotado para o
modelo Gemini atualmente configurado.

## Cenário C — máquina com placa alugada

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---|---:|
| GPU RTX 4090, RunPod | 730 h/mês | US$ 0,34/h (ago/2026) | US$ 248,20 |
| Armazenamento anexo | 0 GB persistente na premissa | Sem preço na tabela; excluído | Não estimado |
| Tráfego de saída | 1,2 GB/mês, estimativa | US$ 0,09/GB (2026) | US$ 0,11 |

**Total conhecido: US$ 248,31/mês**, sem disco, disponibilidade ou operação.
O preço da GPU acompanha o calendário e não o uso.

## Unidades físicas e ponto de equilíbrio

| Grandeza | Volume mensal |
|---|---:|
| Tokens de entrada | 240 milhões |
| Tokens de saída | 60 milhões |
| Horas de GPU | 730 |
| Armazenamento ao fim de um ano | 0,37 GB, estimativa |
| Tráfego de saída | 1,2 GB |

Uma chamada custa US$ 0,0016 com a referência de preço adotada. A GPU custa
US$ 248,20 ÷ 30 = US$ 8,273/dia. O ponto de equilíbrio é aproximadamente
**5.171 chamadas ao modelo por dia**, ou cerca de 1.293 perguntas/dia se cada
pergunta gerar quatro chamadas.

## Recomendação

Recomendo API paga para a carga planejada: 4.000 chamadas/dia ficam abaixo do
ponto de equilíbrio e custam cerca de US$ 192,11/mês, contra US$ 248,31/mês
conhecidos pela GPU. Reavaliaria a decisão se o volume sustentado ultrapassasse
5.171 chamadas/dia, se uma GPU medida entregasse menor custo total ou se
privacidade/latência exigisse execução local.

## O que não foi medido

Não há medição de tráfego real, uso de usuários, tokens de produção, latência
p95 do agente completo, armazenamento em produção nem capacidade da GPU. A
estimativa não inclui o custo do banco gerenciado da alternativa de API porque
a arquitetura projetada usa o PostgreSQL do stack local. As tarifas citadas
são as datas disponíveis na tabela do curso, não cotações atuais.
