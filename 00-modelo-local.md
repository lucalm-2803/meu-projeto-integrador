# Item 4 — execução local do modelo

Medição ao vivo feita em 23/12/2026, neste host Linux x86_64, pelo runner do
Laboratório 05 e pelo protocolo da raiz. A amostra tem 20 perguntas, uma
chamada por vez; os percentis usam interpolação (`statistics.quantiles`,
método `inclusive`). A latência inclui a chamada e a validação da entrada,
conforme `PROTOCOLO.md`.

| Campo | Resultado | Como foi observado |
|---|---|---|
| Modelo | `qwen2.5:3b-instruct-q4_K_M` | `ollama list` |
| Tamanho dos pesos em disco | 1,9 GB | `ollama list` |
| Memória do modelo carregado | 2,2 GB | `ollama ps`; execução em 100% CPU, contexto 4096 |
| Memória do container Ollama | 3,598 GiB de 31,24 GiB | `docker stats --no-stream`, após as chamadas, com o modelo ainda carregado |
| Memória total/ disponível do host | 31 GiB / 20 GiB | `free -h` |
| Processadores lógicos | 4 | `nproc` |
| p50 | 10.618,5 ms | calculado sobre as 20 chamadas |
| p95 | 29.706,3 ms | calculado sobre as 20 chamadas |

Os números brutos e os horários estão em
[`D4-05-laboratorios-E3/medicoes-local-n2.csv`](D4-05-laboratorios-E3/medicoes-local-n2.csv).
O snapshot de memória é do container inteiro, incluindo o runtime do Ollama; não
é uma medição de pico por chamada. `ollama ps` informa separadamente o tamanho
residente do modelo. As medições gravadas originais do laboratório foram
preservadas e não foram tratadas como execução neste host.
