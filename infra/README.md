# Infraestrutura local do AMS

Este stack atende ao caminho completo da Atividade Orientada 1: a API do AMS,
PostgreSQL com pgvector e MinIO para armazenamento de objetos. Não exige conta
AWS nem outro serviço de nuvem.

## Preparar variáveis

Na raiz do repositório, copie o exemplo se `infra/.env` ainda não existir:

```bash
cp infra/.env.example infra/.env
```

Se já existe um `infra/.env` de outro laboratório, não o sobrescreva. O stack
AO1 aceita os valores locais padrão do Compose; para reproduzir exatamente a
configuração validada sem usar esse arquivo, passe
`--env-file infra/.env.example` aos comandos abaixo.

O perfil local tem credenciais de desenvolvimento padrão no Compose. Se
preencher `POSTGRES_PASSWORD`, `OBJETOS_ACCESS_KEY` ou `OBJETOS_SECRET_KEY` no
`infra/.env`, o mesmo valor é usado pelos serviços correspondentes. Não
reutilize esses valores em produção e nunca versione `infra/.env`.

Se você tinha exportado credenciais de um destino remoto no terminal, limpe-as
antes de subir este perfil:

```bash
unset OBJETOS_URL OBJETOS_ACCESS_KEY OBJETOS_SECRET_KEY OBJETOS_BUCKET AWS_DEFAULT_REGION
```

## Subir e conferir

Execute na raiz do repositório:

```bash
docker compose --env-file infra/.env -f infra/docker-compose.yml up -d --build --wait
docker compose --env-file infra/.env -f infra/docker-compose.yml exec -T api python scripts/verifica_stack.py
```

O primeiro comando constrói a imagem e aguarda a saúde da API, do banco e do
armazenamento de objetos. O verificador precisa rodar dentro do serviço `api`,
onde `banco` e `objetos` são nomes resolvidos pela rede do Compose. Deve
imprimir três verificações aprovadas e sair com código zero.

Para abrir a API localmente, use <http://localhost:8000/docs>. A rota
`/saude` confirma que a aplicação está respondendo.

## Busca vetorial no domínio

O exemplo seleciona 50 registros da amostra AI4I de manutenção industrial,
transforma os textos localmente em vetores de 384 dimensões e consulta pgvector
por distância de cosseno. Não baixa um modelo nem envia dados a um serviço
externo.

```bash
docker compose --env-file infra/.env -f infra/docker-compose.yml exec -T api python scripts/busca_dominio.py
```

A saída mostra a consulta e os cinco registros mais próximos, com a distância
e o trecho correspondente.

## Encerrar

```bash
docker compose --env-file infra/.env -f infra/docker-compose.yml down
```

`down` remove os containers, mas preserva os volumes nomeados. Use `down -v`
somente se quiser apagar os dados persistidos do banco e do MinIO.

### Acesso ao Docker

Em máquinas onde o usuário não tem acesso ao socket Docker, prefixe os comandos
`docker compose` com `sudo -A`. Se o usuário já tiver permissão, não precisa
desse prefixo. Não execute os comandos Python com privilégios administrativos.
