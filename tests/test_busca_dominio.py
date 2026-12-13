from __future__ import annotations

from scripts.busca_dominio import (
    DIMENSAO,
    QUANTIDADE,
    carregar_trechos,
    vetorizar,
)


def test_carrega_cinquenta_trechos_do_dominio_ams() -> None:
    trechos = carregar_trechos()

    assert len(trechos) == QUANTIDADE
    assert len({identificador for identificador, _ in trechos}) == QUANTIDADE
    assert all("manutenção industrial" in texto for _, texto in trechos)


def test_vetores_têm_dimensão_fixa_e_são_normalizados() -> None:
    vetores = vetorizar(["falha de torque em máquina industrial", "desgaste de ferramenta"])

    assert vetores.shape == (2, DIMENSAO)
    assert all(abs(float(norma) - 1.0) < 1e-6 for norma in (vetores**2).sum(axis=1) ** 0.5)
