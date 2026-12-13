"""Verifica a API, o PostgreSQL/pgvector e o armazenamento S3 do stack local."""

from __future__ import annotations

import os
from collections.abc import Callable

import boto3
import httpx
import psycopg
from botocore.exceptions import BotoCoreError, ClientError


def _obrigatoria(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise RuntimeError(f"a variável {nome} não está definida")
    return valor


def _verificar_banco() -> str:
    url = _obrigatoria("BANCO_URL")
    with psycopg.connect(url, connect_timeout=5) as conexao:
        conexao.execute("CREATE EXTENSION IF NOT EXISTS vector")
        extensao = conexao.execute(
            "SELECT extversion FROM pg_extension WHERE extname = 'vector'"
        ).fetchone()
    if extensao is None:
        raise RuntimeError("a extensão pgvector não está habilitada")
    return f"PostgreSQL respondeu; pgvector {extensao[0]} habilitado"


def _verificar_objetos() -> str:
    endpoint = _obrigatoria("OBJETOS_URL")
    bucket = _obrigatoria("OBJETOS_BUCKET")
    cliente = boto3.client(
        "s3",
        endpoint_url=endpoint,
        region_name=os.environ.get("AWS_DEFAULT_REGION", "us-east-1"),
        aws_access_key_id=_obrigatoria("OBJETOS_ACCESS_KEY"),
        aws_secret_access_key=_obrigatoria("OBJETOS_SECRET_KEY"),
    )
    buckets = {item["Name"] for item in cliente.list_buckets().get("Buckets", [])}
    if bucket not in buckets:
        cliente.create_bucket(Bucket=bucket)

    chave = "_verificacao/stack.txt"
    cliente.put_object(Bucket=bucket, Key=chave, Body=b"ok")
    cliente.delete_object(Bucket=bucket, Key=chave)
    return f"serviço S3 respondeu; bucket {bucket!r} aceita gravação e remoção"


def _verificar_api() -> str:
    resposta = httpx.get("http://127.0.0.1:8000/saude", timeout=5.0)
    resposta.raise_for_status()
    if resposta.json().get("status") != "ok":
        raise RuntimeError("a rota /saude não informou status ok")
    return "API respondeu em /saude"


def _relatar(
    nome: str,
    verificacao: Callable[[], str],
    remedio: str,
) -> bool:
    try:
        detalhe = verificacao()
    except (
        BotoCoreError,
        ClientError,
        httpx.HTTPError,
        psycopg.Error,
        RuntimeError,
        ValueError,
        OSError,
    ) as erro:
        print(f"❌ {nome}: {type(erro).__name__}.")
        print(f"   O que fazer: {remedio}")
        return False
    print(f"✅ {nome}: {detalhe}")
    return True


def main() -> int:
    print("Verificação do stack AMS\n")
    resultados = (
        _relatar(
            "Banco e pgvector",
            _verificar_banco,
            "confira POSTGRES_PASSWORD em infra/.env e se o serviço banco está saudável.",
        ),
        _relatar(
            "Armazenamento de objetos",
            _verificar_objetos,
            "confira OBJETOS_ACCESS_KEY, OBJETOS_SECRET_KEY, OBJETOS_BUCKET e o serviço objetos.",
        ),
        _relatar(
            "Aplicação",
            _verificar_api,
            "confira os logs do serviço api e se a rota /saude responde.",
        ),
    )
    falhas = resultados.count(False)
    print()
    if falhas:
        print(f"❌ {falhas} verificação(ões) falharam.")
        return 1
    print("✅ Todos os serviços responderam.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
