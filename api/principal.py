"""Aplicação HTTP do projeto: decisão da linha de base e saúde do banco."""

from __future__ import annotations

import os

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel

from .adaptador_baseline import decidir
from .ferramentas import roteador

app = FastAPI(title="API do projeto")
app.include_router(roteador)


class Caso(BaseModel):
    texto: str
    prioridade: int = 3


class Decisao(BaseModel):
    decisao: str
    fonte: str


def conexao() -> psycopg.Connection:
    """Abre uma conexão nova para que a rota também se recupere após uma queda."""
    return psycopg.connect(os.environ["BANCO_URL"], connect_timeout=3)


@app.get("/health")
def saude() -> dict:
    """Devolve o estado individual da API e do banco."""
    estado = {"api": "ok"}
    try:
        with conexao() as banco:
            banco.execute("SELECT 1")
        estado["banco"] = "ok"
    except Exception:  # noqa: BLE001 — a rota traduz a falha em estado de saúde
        estado["banco"] = "falhou"
    pronto = all(valor == "ok" for valor in estado.values())
    return {"pronto": pronto, "detalhe": estado}


@app.post("/decidir", response_model=Decisao)
def rota_decidir(caso: Caso) -> Decisao:
    return decidir(caso.texto, caso.prioridade)
