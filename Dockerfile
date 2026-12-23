# A imagem do meu projeto — Laboratório 01 (D4-E1, slides 32 e 33).
#
# A estrutura abaixo é a do slide 27 (construção em dois estágios). As linhas
# marcadas com ┌ PREENCHER ┐ são as que faltam; nada mais muda.
#
# Duas regras antes de começar:
#   1. O arquivo de exclusões (.dockerignore) se escreve ANTES da primeira
#      construção (slide 32, item 3).
#   2. Complete os dois blocos do primeiro estágio na ordem em que eles estão —
#      a ordem é parte do exercício, e a folha de observação pede a conta.

FROM python:3.12 AS construcao

WORKDIR /app

COPY requirements.txt .
RUN mkdir -p /instalado && pip install --prefix=/instalado -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

# Este COPY já está pronto — ele traz as bibliotecas E os programas de linha
# de comando que o pip instalou no primeiro estágio:
COPY --from=construcao /instalado /usr/local

COPY src/ /app/src/
COPY api/ /app/api/
COPY scripts/ /app/scripts/
COPY data/amostra/ai4i2020.csv /app/data/amostra/ai4i2020.csv

ENV PYTHONPATH=/app/src

CMD ["uvicorn", "api.principal:app", "--host", "0.0.0.0", "--port", "8000"]
