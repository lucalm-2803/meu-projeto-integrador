"""Carrega 50 registros do domínio AMS e demonstra busca vetorial com pgvector.

Os vetores são gerados localmente por hashing de unigramas e bigramas. Isso
mantém a demonstração reproduzível e independente de chaves ou serviços externos.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import HashingVectorizer

RAIZ = Path(__file__).resolve().parents[1]
ARQUIVO_DADOS = RAIZ / "data" / "amostra" / "ai4i2020.csv"
DIMENSAO = 384
QUANTIDADE = 50
CONSULTA_PADRAO = (
    "máquina industrial com temperatura do ar alta, temperatura do processo alta, "
    "torque alto, rotação baixa, desgaste da ferramenta alto e risco de falha"
)

MODOS_FALHA = {
    "TWF": "desgaste da ferramenta",
    "HDF": "dissipação de calor",
    "PWF": "potência",
    "OSF": "sobrecarga mecânica",
    "RNF": "falha aleatória",
}


def _categoria(
    valor: float,
    limite_baixo: float,
    limite_alto: float,
    rotulo: str,
    estado_baixo: str,
    estado_alto: str,
) -> str:
    if valor < limite_baixo:
        return f"{rotulo} {estado_baixo}"
    if valor > limite_alto:
        return f"{rotulo} {estado_alto}"
    return f"{rotulo} normal"


def descrever_registro(registro: pd.Series) -> str:
    temperatura_ar = float(registro["Air temperature [K]"])
    temperatura_processo = float(registro["Process temperature [K]"])
    rotacao = float(registro["Rotational speed [rpm]"])
    torque = float(registro["Torque [Nm]"])
    desgaste = float(registro["Tool wear [min]"])

    modos = [
        descricao
        for coluna, descricao in MODOS_FALHA.items()
        if int(registro[coluna]) == 1
    ]
    modos_texto = ", ".join(modos) if modos else "nenhum modo específico identificado"
    falha = "presente" if int(registro["Machine failure"]) == 1 else "não identificada"
    faixa_temperatura_ar = _categoria(
        temperatura_ar, 300.0, 301.0, "temperatura do ar", "baixa", "alta"
    )
    faixa_temperatura_processo = _categoria(
        temperatura_processo,
        309.5,
        310.5,
        "temperatura do processo",
        "baixa",
        "alta",
    )
    faixa_rotacao = _categoria(rotacao, 1400, 2000, "rotação", "baixa", "alta")
    faixa_torque = _categoria(torque, 20, 50, "torque", "baixo", "alto")
    faixa_desgaste = _categoria(desgaste, 100, 200, "desgaste", "baixo", "alto")

    return (
        f"Ordem de manutenção industrial da máquina tipo {registro['Type']}. "
        f"Temperatura do ar {temperatura_ar:.1f} kelvin, "
        f"{faixa_temperatura_ar}; "
        f"temperatura do processo {temperatura_processo:.1f} kelvin, "
        f"{faixa_temperatura_processo}; "
        f"rotação {rotacao:.0f} rpm, "
        f"{faixa_rotacao}; "
        f"torque {torque:.1f} Nm, {faixa_torque}; "
        f"desgaste da ferramenta {desgaste:.0f} minutos, "
        f"{faixa_desgaste}. "
        f"Falha de máquina {falha}; modo de falha: {modos_texto}."
    )


def carregar_trechos() -> list[tuple[str, str]]:
    if not ARQUIVO_DADOS.is_file():
        raise FileNotFoundError(f"não encontrei a amostra do domínio: {ARQUIVO_DADOS}")
    quadro = pd.read_csv(ARQUIVO_DADOS, encoding="utf-8-sig")
    if len(quadro) < QUANTIDADE:
        raise ValueError(
            f"a amostra tem {len(quadro)} registros; são necessários pelo menos "
            f"{QUANTIDADE}"
        )
    escolhidos = quadro.sample(n=QUANTIDADE, random_state=2026).sort_values("UDI")
    return [
        (f"AI4I-{int(registro['UDI']):05d}", descrever_registro(registro))
        for _, registro in escolhidos.iterrows()
    ]


def vetorizador() -> HashingVectorizer:
    return HashingVectorizer(
        n_features=DIMENSAO,
        alternate_sign=False,
        norm="l2",
        ngram_range=(1, 2),
        strip_accents="unicode",
        token_pattern=r"(?u)\b\w+\b",
    )


def vetorizar(textos: list[str]) -> np.ndarray:
    vetores = vetorizador().transform(textos).toarray().astype(np.float32)
    if vetores.shape != (len(textos), DIMENSAO):
        raise ValueError(f"dimensão inesperada para os vetores: {vetores.shape}")
    if np.any(np.linalg.norm(vetores, axis=1) == 0):
        raise ValueError("um trecho gerou vetor zero; confira o texto de entrada")
    return vetores


def _literal_vetor(vetor: np.ndarray) -> str:
    return "[" + ",".join(f"{valor:.8f}" for valor in vetor) + "]"


def executar(consulta: str) -> list[tuple[str, str, float]]:
    banco_url = os.environ.get("BANCO_URL", "").strip()
    if not banco_url:
        raise RuntimeError(
            "BANCO_URL não está definida; rode este comando dentro do serviço api"
        )

    trechos = carregar_trechos()
    vetores = vetorizar([texto for _, texto in trechos])
    vetor_consulta = vetorizar([consulta])[0]

    import psycopg

    with psycopg.connect(banco_url) as conexao:
        with conexao.cursor() as cursor:
            cursor.execute("CREATE EXTENSION IF NOT EXISTS vector")
            cursor.execute(
                f"""
                CREATE TABLE IF NOT EXISTS trechos_manutencao (
                    id text PRIMARY KEY,
                    trecho text NOT NULL,
                    vetor vector({DIMENSAO}) NOT NULL
                )
                """
            )
            cursor.execute("TRUNCATE TABLE trechos_manutencao")
            cursor.executemany(
                """
                INSERT INTO trechos_manutencao (id, trecho, vetor)
                VALUES (%s, %s, %s::vector)
                """,
                [
                    (identificador, texto, _literal_vetor(vetor))
                    for (identificador, texto), vetor in zip(trechos, vetores, strict=True)
                ],
            )
            cursor.execute(
                """
                SELECT id, trecho, vetor <=> %s::vector AS distancia
                FROM trechos_manutencao
                ORDER BY vetor <=> %s::vector
                LIMIT 5
                """,
                (_literal_vetor(vetor_consulta), _literal_vetor(vetor_consulta)),
            )
            resultados = cursor.fetchall()

    if len(resultados) != 5:
        raise RuntimeError(f"a busca deveria retornar 5 resultados; retornou {len(resultados)}")
    return [
        (identificador, trecho, float(distancia))
        for identificador, trecho, distancia in resultados
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--consulta", default=CONSULTA_PADRAO)
    args = parser.parse_args()

    print(f"Trechos do domínio carregados: {QUANTIDADE}")
    print(f"Consulta: {args.consulta}\n")
    for posicao, (identificador, trecho, distancia) in enumerate(
        executar(args.consulta), start=1
    ):
        print(f"{posicao}. {identificador} — distância de cosseno: {distancia:.4f}")
        print(f"   {trecho}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
