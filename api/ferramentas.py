"""Roteador de ferramentas reservado para a extensão da disciplina seguinte."""

from fastapi import APIRouter

roteador = APIRouter(prefix="/tools", tags=["ferramentas"])
