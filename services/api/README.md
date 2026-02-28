# Kyro API

FastAPI backend service for Kyro MVP.

## Implemented Modules

- `auth`
  - `POST /auth/signup`
  - `POST /auth/login`
  - `POST /auth/logout`
  - `GET /auth/me`
- `profiles`
  - `GET /profile`
  - `PUT /profile`

## Migrations (Alembic)

Alembic is the source of truth for schema evolution.

### Apply latest migrations
```powershell
..\..\venv\Scripts\alembic -c alembic.ini upgrade head
```

### Create a new migration
```powershell
..\..\venv\Scripts\alembic -c alembic.ini revision --autogenerate -m "describe change"
```

### Roll back one migration
```powershell
..\..\venv\Scripts\alembic -c alembic.ini downgrade -1
```

`alembic/env.py` reads `KYRO_DATABASE_URL` via `app.core.config.Settings`.

## Local Run

```powershell
..\..\venv\Scripts\python -m uvicorn app.main:app --reload
```

## Tests

```powershell
..\..\venv\Scripts\python -m pytest -q -p no:cacheprovider
```
