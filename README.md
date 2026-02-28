# Kyro

Kyro is an MVP wellness coaching platform with domain-specific planning for nutrition, fitness, and health.

## Current Implementation Status

Implemented so far:
- Local database infrastructure via Docker Compose (`infra/docker-compose.yml`) with `pgvector` enabled on init.
- FastAPI backend scaffold at `services/api`.
- Auth endpoints:
  - `POST /auth/signup`
  - `POST /auth/login`
  - `POST /auth/logout`
  - `GET /auth/me`
- Profile endpoints:
  - `GET /profile`
  - `PUT /profile`
- Structured API error envelope.
- Test coverage for auth/profile integration flows.
- Alembic migration setup with initial revision.

Detailed progress notes are tracked in [`docs/IMPLEMENTATION_PROGRESS.md`](./docs/IMPLEMENTATION_PROGRESS.md).

## Local Development

1. Start database:
```powershell
docker compose -f infra/docker-compose.yml up -d db
```

2. Install backend dependencies (from repo root):
```powershell
.\venv\Scripts\python -m pip install -e ".\services\api[dev]"
```

3. Apply database migrations:
```powershell
cd services/api
..\..\venv\Scripts\alembic -c alembic.ini upgrade head
```

4. Run API server:
```powershell
..\..\venv\Scripts\python -m uvicorn app.main:app --reload
```

5. Run tests:
```powershell
..\..\venv\Scripts\python -m pytest -q -p no:cacheprovider
```
