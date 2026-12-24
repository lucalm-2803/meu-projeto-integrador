# Protocolo mínimo de avaliação do modelo

**Projeto:** AMS — Assistente de Manutenção Segura

Os arquivos originais `medicoes-local.csv` e `medicoes-api.csv` do Laboratório
05 usam as respostas gravadas fornecidas pelo pacote; a origem `gravado`
preserva a latência da máquina que produziu cada gravação. A medição ao vivo
adicional da entrega N2 está em `D4-05-laboratorios-E3/medicoes-local-n2.csv`,
com o mesmo protocolo, executada neste host e descrita em `00-modelo-local.md`.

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
