"""Verifica os seis serviços do stack local N2."""

from __future__ import annotations

import os
from collections.abc import Callable

import boto3
import httpx
import psycopg
from botocore.exceptions import BotoCoreError, ClientError

ERROS_VERIFICAVEIS = (
    BotoCoreError,
    ClientError,
    httpx.HTTPError,
    psycopg.Error,
    RuntimeError,
    ValueError,
    OSError,
)


class Resultado:
    def __init__(self, detalhe: str, neutro: bool = False) -> None:
        self.detalhe = detalhe
        self.neutro = neutro


def _obrigatoria(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise RuntimeError(f"{nome} não definida")
    return valor


def _verificar_banco() -> Resultado:
    with psycopg.connect(_obrigatoria("BANCO_URL"), connect_timeout=5) as conexao:
        conexao.execute("SELECT 1")
        conexao.execute("CREATE EXTENSION IF NOT EXISTS vector")
        extensao = conexao.execute(
            "SELECT extversion FROM pg_extension WHERE extname = 'vector'"
        ).fetchone()
    if extensao is None:
        raise RuntimeError("extensão pgvector indisponível")
    return Resultado(f"PostgreSQL e pgvector {extensao[0]} respondem")


def _verificar_objetos() -> Resultado:
    endpoint = _obrigatoria("OBJETOS_URL")
    bucket = _obrigatoria("OBJETOS_BUCKET")
    cliente = boto3.client(
        "s3",
        endpoint_url=endpoint,
        region_name=os.environ.get("AWS_DEFAULT_REGION", "us-east-1"),
        aws_access_key_id=_obrigatoria("OBJETOS_ACCESS_KEY"),
        aws_secret_access_key=_obrigatoria("OBJETOS_SECRET_KEY"),
    )
    existentes = {item["Name"] for item in cliente.list_buckets().get("Buckets", [])}
    if bucket not in existentes:
        cliente.create_bucket(Bucket=bucket)
    chave = "_verificacao/stack.txt"
    cliente.put_object(Bucket=bucket, Key=chave, Body=b"ok")
    cliente.delete_object(Bucket=bucket, Key=chave)
    return Resultado(f"bucket {bucket!r}: gravação e remoção concluídas")


def _verificar_modelo() -> Resultado:
    base = _obrigatoria("MODELO_URL").rstrip("/")
    resposta = httpx.get(f"{base}/models", timeout=5.0)
    resposta.raise_for_status()
    dados = resposta.json()
    modelos = dados.get("data") if isinstance(dados, dict) else None
    if modelos:
        nomes = [item.get("id", "sem nome") for item in modelos]
        return Resultado("modelos disponíveis: " + ", ".join(nomes))
    return Resultado("Ollama responde, mas ainda não há pesos baixados", neutro=True)


def _verificar_http(nome: str, url: str, timeout: float = 5.0) -> Resultado:
    resposta = httpx.get(url, timeout=timeout)
    resposta.raise_for_status()
    return Resultado(f"HTTP {resposta.status_code}")


def _verificar_api() -> Resultado:
    base = os.environ.get("API_URL", "http://127.0.0.1:8000").rstrip("/")
    resposta = httpx.get(f"{base}/health", timeout=10.0)
    resposta.raise_for_status()
    estado = resposta.json()
    if not isinstance(estado, dict) or not estado.get("pronto"):
        detalhes = estado.get("detalhe", {}) if isinstance(estado, dict) else {}
        falhas = [nome for nome, valor in detalhes.items() if valor == "falhou"]
        raise RuntimeError("API não pronta" + (f": {', '.join(falhas)}" if falhas else ""))
    docs = httpx.get(f"{base}/docs", timeout=5.0)
    docs.raise_for_status()
    contrato = httpx.get(f"{base}/openapi.json", timeout=5.0)
    contrato.raise_for_status()
    caminhos = contrato.json().get("paths", {})
    if not {"/health", "/decidir"}.issubset(caminhos):
        raise RuntimeError("contrato OpenAPI sem /health ou /decidir")
    ferramentas = httpx.get(f"{base}/tools", timeout=5.0)
    if ferramentas.status_code != 404:
        raise RuntimeError("o roteador /tools deveria estar vazio")
    return Resultado("/health e /docs respondem; /tools está vazio")


def _relatar(nome: str, verificacao: Callable[[], Resultado], remedio: str) -> bool:
    try:
        resultado = verificacao()
    except ERROS_VERIFICAVEIS as erro:
        print(f"❌ {nome}: {type(erro).__name__}.")
        print(f"   O que fazer: {remedio}")
        return False
    marca = "➖" if resultado.neutro else "✅"
    print(f"{marca} {nome}: {resultado.detalhe}")
    return True


def main() -> int:
    verificacoes = (
        ("Banco e pgvector", _verificar_banco,
         "confira POSTGRES_PASSWORD e se o serviço banco está saudável."),
        ("Armazenamento S3", _verificar_objetos,
         "confira OBJETOS_URL, credenciais e o serviço objetos."),
        ("Modelo local", _verificar_modelo,
         "confira MODELO_URL e o serviço modelo."),
        ("Automação n8n", lambda: _verificar_http(
            "n8n", f"{_obrigatoria('AUTOMACAO_URL').rstrip('/')}/healthz"),
         "confira AUTOMACAO_URL e os logs do serviço automacao."),
        ("Rastros Phoenix", lambda: _verificar_http(
            "Phoenix", _obrigatoria("RASTROS_URL").rstrip("/") + "/"),
         "confira RASTROS_URL e os logs do serviço rastros."),
        ("API FastAPI", _verificar_api,
         "confira /health, /docs e os logs do serviço api."),
    )
    print("Verificação do stack N2\n")
    resultados = [
        _relatar(nome, verificacao, remedio)
        for nome, verificacao, remedio in verificacoes
    ]
    falhas = resultados.count(False)
    print()
    if falhas:
        print(f"❌ {falhas} verificação(ões) falharam.")
        return 1
    print("✅ Todos os serviços responderam; avisos neutros não bloqueiam o stack.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
