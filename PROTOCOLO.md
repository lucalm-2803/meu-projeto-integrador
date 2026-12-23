# Protocolo mínimo de avaliação do modelo

**Projeto:** AMS — Assistente de Manutenção Segura

As medições desta entrega usam as respostas gravadas fornecidas pelo pacote do
Laboratório 05. A origem `gravado` preserva a latência medida na máquina que
produziu cada gravação; ela não representa a latência desta máquina.

## 1. Unidade de custo — em que eu conto o consumo do modelo

- [x] tokens (entrada e saída, contados separadamente)
- [ ] requisições (cada chamada vale uma)
- [ ] horas de máquina (o que conta é o tempo de pé, não o uso)
- [ ] outra: ________________________________

## 2. Composição da latência — o que entra no número que eu chamo de latência

- [x] só a chamada ao modelo (do envio do pedido até a resposta pronta)
- [x] a validação da entrada (montar o corpo, conferir o esquema)
- [ ] a espera na fila do serviço (tempo de resposta menos tempo de processamento)

## 3. Como calculo o p50 e o p95 sobre a amostra

- [x] interpolado: o percentil cai entre duas medições e é a média ponderada
      das duas (o mesmo que `statistics.quantiles(..., method="inclusive")`)
- [ ] vizinho mais próximo por posto: ordena as vinte medições e toma a de
      posto 10 para o p50 e a de posto 19 para o p95

## 4. Premissa de concorrência — com quantas chamadas simultâneas eu medi

- [x] uma chamada por vez (nada mais rodando na máquina)
- [ ] várias simultâneas: quantas? ________________
