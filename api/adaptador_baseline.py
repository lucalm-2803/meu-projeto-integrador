"""Regra-base de prioridade exposta pelo contrato HTTP do laboratório."""

from __future__ import annotations


def decidir(texto: str, prioridade: int = 3) -> dict[str, str]:
    """Traduz a prioridade do caso em uma ação e identifica a regra usada."""
    if prioridade <= 2:
        decisao = "atender agora"
    elif prioridade == 3:
        decisao = "agendar na janela da semana"
    else:
        decisao = "aguardar próxima janela"
    return {"decisao": decisao, "fonte": "linha de base"}
