# Recomendação de arquitetura — AMS

**1. Recomendação**

Para a projeção declarada de 1.000 perguntas de usuário por dia e 4 chamadas
ao modelo por pergunta, usar API paga é a opção de menor custo direto; manter
a GPU alugada como alternativa caso o volume ultrapasse cerca de 5.171
chamadas ao modelo por dia.

**2. Premissas**

| Premissa | Valor | Fonte |
|---|---:|---|
| Usuários ativos | 1.000 | Escala-base da folha; cenário, não medição |
| Perguntas por usuário/dia | 1 | Premissa de planejamento declarada |
| Chamadas internas por pergunta | 4 | Limite inferior da faixa 4–5 da tabela, seção 3 |
| Tokens por chamada | 2.000 entrada + 500 saída | Tabela de preços, seção 4 |
| Dias/mês | 30 | Tabela de preços, seção 4 |
| Utilização da GPU | 12% | Exemplo didático de 3 h produtivas em 24 h; não medido |
| Tráfego estimado | 1,2 GB/mês | Aproximação de payload por chamada; medir em produção |
| Logs | 1 KB por avaliação (1.000/dia) | Reserva de planejamento; estimativa de 0,37 GB após 1 ano |

**3. Conta**

Preços da `TABELA-DE-PRECOS.pdf` compilada em 02/09/2026. A API usa a linha
gpt-4.1 mini (US$ 0,40/M entrada e US$ 1,60/M saída, abr/2026); a placa é
RTX 4090 RunPod (US$ 0,34/h, ago/2026). O preço de tráfego é US$ 0,09/GB
(2026).

| Opção | Volume que sustenta | Custo mensal estimado |
|---|---:|---:|
| API gratuita | Até ~16 chamadas ao modelo/dia (≈4 perguntas/dia) | US$ 0; insuficiente para 4.000 chamadas/dia |
| API paga + Render Free | 4.000 chamadas/dia; 120.000/mês | US$ 192,11, incluindo 1,2 GB de tráfego |
| RTX 4090 + tráfego | 730 h/mês e 4.000 chamadas/dia projetadas | US$ 248,31; disco e operação excluídos |

Uma chamada custa US$ 0,0016; a placa custa US$ 248,20/mês. O cruzamento é
(248,20 ÷ 30) ÷ 0,0016 = **5.171 chamadas ao modelo/dia**, ou cerca de
1.293 perguntas/dia com 4 chamadas cada. Os custos de banco gerenciado e
armazenamento de objetos são zero nesta projeção porque a arquitetura atual
não os usa (vetores em memória e sem bucket). Se isso mudar, a conta precisa
ser refeita; a tabela indica piso de US$ 50/mês para banco vetorial gerenciado.

**4. Gatilho para rever**

Refazer a conta quando a média passar de 5.171 chamadas ao modelo/dia, ou
quando mudarem o número de chamadas, os tokens por chamada, o preço datado do
modelo, a tarifa da GPU ou o requisito de latência. Com 1.000 perguntas/dia,
cinco chamadas por pergunta já levam a API a US$ 240/mês, muito perto do custo
fixo da GPU.

**5. O que não foi considerado**

O volume e os tokens são premissas, não medições; a aplicação publicada hoje
é uma linha de base sem chamadas ao modelo. Não foi cotado o preço atual do
Gemini padrão do projeto, armazenamento persistente, banco gerenciado,
operação/indisponibilidade da GPU, conversão para reais ou hospedagem
always-on. O Render Free teve despertar medido de 26,57 s após inatividade;
isso pode não atender à latência de uma operação real. Os valores da tabela
são uma comparação acadêmica datada, não uma proposta comercial.
