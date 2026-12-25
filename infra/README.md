# Stack local da entrega N2

O Compose sobe os seis serviços exigidos: PostgreSQL com pgvector, MinIO,
Ollama, n8n, Phoenix e a API FastAPI. O projeto Compose tem nome próprio (`n2-stack`) e as portas publicadas ficam
limitadas a `127.0.0.1`; assim, ele não substitui os containers AO1 existentes
nem expõe os serviços à rede local. `COMPOSE_PROJECT_NAME` em `infra/.env`
pode selecionar outro namespace de containers e volumes para preservar dados
de uma execução anterior.

## Preparação

Se `infra/.env` ainda não existir, copie o exemplo:

```bash
cp infra/.env.example infra/.env
```

Preencha `POSTGRES_PASSWORD`, `OBJETOS_ACCESS_KEY`, `OBJETOS_SECRET_KEY` e
`N8N_ENCRYPTION_KEY` no arquivo privado. A senha do PostgreSQL é usada também
em uma URL de conexão; para senhas com caracteres reservados de URL, preencha
`POSTGRES_PASSWORD_URLENCODED` com a versão percent-encoded. Para gerar uma
chave n8n, use `openssl rand -hex 32`. Não sobrescreva um `infra/.env`
existente e nunca o adicione ao Git. As portas podem ser alteradas se já
estiverem ocupadas.

## Subir e conferir

Execute na raiz do repositório:

```bash
docker compose --env-file infra/.env -f infra/docker-compose.yml up -d --build --wait
docker compose --env-file infra/.env -f infra/docker-compose.yml ps
docker compose --env-file infra/.env -f infra/docker-compose.yml exec -T api python scripts/verifica_stack.py
```

O verificador testa o banco e pgvector, uma operação de gravação no bucket S3,
o modelo, n8n, Phoenix, `/health`, `/docs` e o roteador `/tools` vazio. O
modelo pode estar sem pesos: isso aparece como aviso, não como falha do stack.

Para baixar o modelo usado na medição local:

```bash
docker compose --env-file infra/.env -f infra/docker-compose.yml exec modelo ollama pull qwen2.5:3b-instruct-q4_K_M
```

Depois, a medição do Laboratório 05 pode ser refeita do host, com o protocolo
da raiz e o projeto de referência do pacote N2:

```bash
MODELO_URL=http://127.0.0.1:11434/v1 MODELO_NOME=qwen2.5:3b-instruct-q4_K_M \
  python D4-05-laboratorios-E3/esqueleto-lab05/medir.py --origem local \
  --referencia D04-N2/D4-09-fechar-a-n2/projeto-referencia \
  --saida D4-05-laboratorios-E3/medicoes-local-n2.csv
```

## Endereços locais

Os endereços abaixo são os padrões do exemplo. Nesta máquina, `infra/.env`
usa a porta `18000` para a API, `15432` para o banco, `15678` para n8n e
`16006` para Phoenix; portanto, a documentação da API fica em
`http://localhost:18000/docs`.

| Serviço | Endereço |
|---|---|
| API e OpenAPI | `http://localhost:8000/docs` |
| Saúde da API | `http://localhost:8000/health` |
| Modelo Ollama | `http://localhost:11434` |
| n8n | `http://localhost:5678` |
| Phoenix | `http://localhost:6006` |

As portas são configuráveis no `infra/.env`. O banco também é publicado apenas
em localhost para ferramentas de desenvolvimento; MinIO permanece acessível
somente pela rede interna do Compose.

## Testes e encerramento

```bash
python -m pytest -q tests/test_principal.py
python D4-05-laboratorios-E3/teste-lab04.py
python D4-05-laboratorios-E3/teste-lab05.py
docker compose --env-file infra/.env -f infra/docker-compose.yml down
```

`down` remove os containers e preserva os volumes nomeados. Use `down -v`
somente se quiser apagar os dados persistidos do banco, MinIO, Ollama, n8n e
Phoenix.
