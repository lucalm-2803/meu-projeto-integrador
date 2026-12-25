# Ficha de custo — AMS

## Escopo e preços usados

Esta é uma projeção declarada para o agente pretendido, não uma medição de
produção. A API pública atual do laboratório (`/decidir`) usa a linha de base
determinística e não faz chamadas a LLM nem a GPU.

Para manter a conta reproduzível, usei os preços da `TABELA-DE-PRECOS.pdf`,
compilada em 02/09/2026: gpt-4.1 mini (US$ 0,40/M tokens de entrada e
US$ 1,60/M de saída, abr/2026), RTX 4090 RunPod (US$ 0,34/h, ago/2026) e
transferência de saída (US$ 0,09/GB, 2026). O cenário de API é uma referência
do material, não uma cotação do Gemini usado como padrão no projeto. O preço
de referência no código para `gemini-3.5-flash-lite` não tem data e, por isso,
não foi usado como preço atual.

## 1. O que o projeto faz e quanto é chamado

- **O que faz:** avalia ordens de serviço industriais com leituras de sensores,
  estima risco de falha e apoia o técnico com recomendações de segurança.
- **Quem chama, e com que frequência:** premissa de planejamento de 1.000
  usuários ativos, cada um enviando 1 pergunta por dia. Não é volume medido.
- **Tamanho típico:** 2.000 tokens de entrada e 500 de saída por chamada ao
  modelo, conforme a premissa da seção 4 da tabela de preços. Adotei 4 chamadas
  internas por pergunta, no limite inferior da amplificação de 4–5 chamadas
  descrita na seção 3.

## 2. Premissas

| Premissa | Valor adotado | De onde veio |
|---|---:|---|
| Usuários ativos | 1.000 | Escala-base pedida na folha de projeção |
| Perguntas por usuário/dia | 1 | Premissa declarada; sem telemetria de usuários |
| Chamadas ao modelo por pergunta | 4 | Premissa conservadora dentro da faixa 4–5 da tabela, seção 3 |
| Requisições ao modelo por dia | 4.000 | 1.000 × 1 × 4 |
| Tokens de entrada por chamada | 2.000 | Tabela, seção 4 |
| Tokens de saída por chamada | 500 | Tabela, seção 4 |
| Dias de operação por mês | 30 | Tabela, seção 4 |
| Armazenamento de logs após 1 ano | 0,37 GB | Estimativa: 1 KB por avaliação × 1.000 avaliações/dia × 365 dias |
| Transferência de saída | 1,2 GB/mês | Estimativa arredondada de 10 KB por chamada × 120.000 chamadas/mês |
| Utilização da GPU | 12% | Premissa didática: 3 horas produtivas por dia de 24 horas alugadas; não medida |

Os 10 KB por chamada são uma aproximação de planejamento para payloads de
requisição e resposta; o tráfego real deve ser medido. O código registra uma
linha JSON por avaliação bem-sucedida, não o conteúdo integral dos prompts.
Para armazenamento, estimei 1 KB por avaliação (1.000 avaliações/dia), sem
contar retenção adicional ou cópias de segurança.

## 3. Três cenários

### Cenário A — camadas gratuitas

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---:|---:|
| Modelo por API, cota gratuita | Até 16 chamadas/dia (cerca de 4 perguntas/dia) | US$ 0 enquanto dentro da cota; referência da tabela, seção 5 | US$ 0 |
| Banco gerenciado | 0 GB; não usado, busca vetorial local | Não aplicável | US$ 0 |
| Armazenamento de objetos | 0 GB; não usado | Não aplicável | US$ 0 |
| Publicação da API | 1 serviço Render Free | US$ 0/mês (plano selecionado em 23/12/2026) | US$ 0 |

**Total nominal: US$ 0/mês, mas inviável para a carga projetada.** A cota de
referência é 40 mil tokens/dia e 3 chamadas/minuto. Com 2.500 tokens por
chamada, o limite diário é aproximadamente 16 chamadas ao modelo; a projeção
exige 4.000. Ao exceder a cota, a chamada pode receber erro de limite (429) e
o agente deixa de responder.

### Cenário B — API paga

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---:|---:|
| Modelo por API, entrada | 240 milhões de tokens | US$ 0,40/milhão — gpt-4.1 mini (abr/2026) | US$ 96,00 |
| Modelo por API, saída | 60 milhões de tokens | US$ 1,60/milhão — gpt-4.1 mini (abr/2026) | US$ 96,00 |
| Banco gerenciado | 0 GB; não usado na arquitetura atual | Não aplicável | US$ 0 |
| Armazenamento de objetos | 0 GB; não usado | Não aplicável | US$ 0 |
| Tráfego de saída | 1,2 GB | US$ 0,09/GB (2026) | US$ 0,11 |

**Total estimado: US$ 192,11/mês**, sem incluir a hospedagem da aplicação
(Render Free, US$ 0 no plano observado). A conta de tokens é:
120.000 chamadas/mês × (2.000 × US$ 0,40/M + 500 × US$ 1,60/M) = US$ 192,00.

### Cenário C — máquina com placa alugada

| Recurso | Volume | Preço unitário (data) | Custo mensal |
|---|---:|---:|---:|
| Hora de máquina com placa | 730 horas | US$ 0,34/h — RTX 4090, RunPod sob demanda (ago/2026) | US$ 248,20 |
| Armazenamento anexo | 0 GB persistente; não há volume persistente definido | Não cotado na tabela; excluído | Não estimado |
| Tráfego de saída | 1,2 GB | US$ 0,09/GB (2026) | US$ 0,11 |

**Total conhecido: US$ 248,31/mês**, mais eventual disco, disponibilidade e
operação, que não estão cotados. A conta da placa é fixa: 730 × US$ 0,34,
mesmo com 12% de utilização. O volume de 4.000 chamadas/dia não foi testado
numa GPU; capacidade e latência ainda precisam de benchmark.

## 4. Em unidades físicas

| Grandeza | Volume |
|---|---:|
| Tokens de entrada | 240 milhões/mês |
| Tokens de saída | 60 milhões/mês |
| Horas de máquina | 730 h/mês |
| GB armazenados | 0,03 GB ao fim do primeiro mês; estimativa de 0,37 GB ao fim de 1 ano |
| GB trafegados | 1,2 GB/mês |

## 5. Ponto de equilíbrio

- **Ponto de equilíbrio:** aproximadamente **5.171 chamadas ao modelo por
  dia**, ou **1.293 perguntas de usuário por dia** se cada pergunta gerar 4
  chamadas internas.
- **Conta:** uma chamada custa
  (2.000 × 0,40 + 500 × 1,60) / 1.000.000 = **US$ 0,0016**. A placa custa
  US$ 248,20/mês ÷ 30 = **US$ 8,273/dia**. Então US$ 8,273 ÷ US$ 0,0016 =
  **5.170,8 chamadas/dia**.

A tabela da disciplina apresenta cerca de 5.170 requisições/dia. A conta
reproduz esse valor; a diferença de unidade é que aqui explicitei 4 chamadas
internas por pergunta de usuário.

## 6. Recomendação

- **Recomendo:** API paga para a carga de referência e GPU apenas se a carga
  sustentada passar de aproximadamente 5.171 chamadas ao modelo por dia.
- **Porque:** com 4.000 chamadas/dia, a API custa cerca de US$ 192,11/mês e a
  máquina, ao menos US$ 248,31/mês, antes de armazenamento e operação.
- **O que mudaria a recomendação:** volume acima do cruzamento, redução de
  custo da GPU, aumento de chamadas/tokens por pergunta ou um benchmark que
  mostre vantagem de latência/capacidade da máquina.

O Render Free observado dorme após inatividade; o despertar medido foi 26,57 s.
Isso serve para demonstração, mas precisa ser considerado junto ao limite de
latência antes de uma operação real.

## 7. O que não foi medido

Não foram medidos usuários ou perguntas reais, tokens de produção, tentativas
adicionais, latência p95 do agente completo, tráfego de rede, retenção real de
logs, custo de armazenamento de objetos, banco vetorial gerenciado, disco da
GPU, capacidade/ disponibilidade da GPU nem horas de operação humana. A tabela
não é uma cotação atual do Gemini: para orçamento real, atualizar o preço do
modelo efetivamente usado e recalcular com `usageMetadata`. O plano Render
gratuito pode mudar e tem inicialização a frio.
