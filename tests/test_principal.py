"""Testes da API FastAPI usada na entrega N2."""

from __future__ import annotations

from fastapi.testclient import TestClient

from api import principal


class _BancoDisponivel:
    def __enter__(self) -> _BancoDisponivel:
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def execute(self, consulta: str) -> None:
        assert consulta == "SELECT 1"


def test_health_reports_database_and_readiness(monkeypatch) -> None:
    monkeypatch.setattr(principal, "conexao", lambda: _BancoDisponivel())

    resposta = TestClient(principal.app).get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {
        "pronto": True,
        "detalhe": {"api": "ok", "banco": "ok"},
    }


def test_health_reports_database_failure(monkeypatch) -> None:
    def banco_indisponivel():
        raise RuntimeError("banco fora do ar")

    monkeypatch.setattr(principal, "conexao", banco_indisponivel)

    resposta = TestClient(principal.app).get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {
        "pronto": False,
        "detalhe": {"api": "ok", "banco": "falhou"},
    }


def test_decidir_docs_and_empty_tools_router() -> None:
    cliente = TestClient(principal.app)

    resposta = cliente.post("/decidir", json={"texto": "teste", "prioridade": 2})

    assert resposta.status_code == 200
    assert resposta.json() == {
        "decisao": "atender agora",
        "fonte": "linha de base",
    }
    assert cliente.get("/docs").status_code == 200
    assert principal.roteador.prefix == "/tools"
    assert principal.roteador.routes == []
