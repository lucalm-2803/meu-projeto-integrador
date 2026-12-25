# Folha de projeção — AMS

Projeção ilustrativa; os volumes abaixo são premissas, não telemetria de
usuários. Preços em dólares, conforme `TABELA-DE-PRECOS.pdf`, compilada em
02/09/2026.

## Passo 1 — requisições por dia, a partir de mil usuários

| Campo | Valor |
|---|---:|
| Requisições por dia por usuário | 1 requisição/dia por usuário (premissa de planejamento) |
| Chamadas internas por pergunta | 4 chamadas (premissa dentro da faixa 4–5 da tabela, seção 3) |
| **Volume projetado** | **1.000 usuários × 1 × 4 = 4.000 chamadas ao modelo/dia** |

## Passo 2 — custo em API para esse volume

O preço selecionado no material é o do gpt-4.1 mini (intermediário eficiente),
não uma cotação do Gemini padrão do projeto. Cada chamada ao modelo usa a
premissa de 2.000 tokens de entrada e 500 de saída da seção 4 da tabela.

| Campo | Valor |
|---|---:|
| Tokens de entrada por chamada | 2.000 tokens (tabela, seção 4) |
| Tokens de saída por chamada | 500 tokens (tabela, seção 4) |
| Tarifa de entrada | US$ 0,40/milhão (abr/2026) |
| Tarifa de saída | US$ 1,60/milhão (abr/2026) |
| Custo por chamada | (2.000 × 0,40 + 500 × 1,60) / 1.000.000 = **US$ 0,0016** |
| **Custo mensal em API** | 4.000 × 30 × US$ 0,0016 = **US$ 192,00/mês** |

O volume mensal é 120.000 chamadas, 240 milhões de tokens de entrada e
60 milhões de saída. O tráfego estimado de 1,2 GB/mês acrescenta
aproximadamente US$ 0,11, totalizando **US$ 192,11/mês** com essa linha.

## Passo 3 — custo fixo da máquina alugada

| Campo | Valor |
|---|---:|
| Tarifa da máquina | US$ 0,34/h (RTX 4090, RunPod sob demanda, ago/2026) |
| **Custo mensal da máquina** | US$ 0,34 × 730 = **US$ 248,20/mês** |
| Taxa de utilização declarada | **12%** (3 horas produtivas/dia de 24 horas alugadas; exemplo da disciplina, não medido) |

Com 1,2 GB/mês de tráfego, o custo estimado sobe para **US$ 248,31/mês**.
Disco persistente e operação da máquina não estão cotados.

## Passo 4 — volume em que os dois se cruzam

> Custo da máquina por dia = US$ 248,20/mês ÷ 30 dias =
> **US$ 8,273/dia**.
>
> Volume de cruzamento = US$ 8,273/dia ÷ US$ 0,0016 por chamada =
> **5.170,8, aproximadamente 5.171 chamadas ao modelo/dia**.

Com 4 chamadas internas por pergunta, isso equivale a aproximadamente
**1.293 perguntas de usuário por dia**.

## Passo 5 — comparação e conclusão

| Campo | Valor |
|---|---:|
| Volume projetado | 4.000 chamadas ao modelo/dia (1.000 perguntas/dia × 4) |
| Volume de cruzamento | 5.171 chamadas ao modelo/dia (≈1.293 perguntas/dia × 4) |

**Conclusão:** na carga declarada, a API paga custa menos (US$ 192,11/mês,
incluindo tráfego estimado) que a GPU (US$ 248,31/mês, sem disco/operação);
reavaliar se o uso passar de cerca de 5.171 chamadas ao modelo por dia.

### Limites desta conta

O endpoint público atual é uma linha de base que não chama LLM. Não há
telemetria de produção para validar usuários, volume, tokens ou latência.
Também não se usou preço do Gemini porque a tabela de referência não fornece
uma linha datada para o modelo padrão atual; atualize essa tarifa antes de
tomar uma decisão financeira real.
