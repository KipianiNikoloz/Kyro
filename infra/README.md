# Infrastructure (Local Dev)

## Database

Compose file:
- `infra/docker-compose.yml`

Features:
- PostgreSQL 16 with `pgvector` image.
- Persistent named volume (`kyro_postgres_data`).
- Health check using `pg_isready`.
- Init script mount from `infra/initdb`.

## Usage

Start DB:
```powershell
docker compose -f infra/docker-compose.yml up -d db
```

Stop DB:
```powershell
docker compose -f infra/docker-compose.yml down
```

Reset DB data volume:
```powershell
docker compose -f infra/docker-compose.yml down -v
```
