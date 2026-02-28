# Implementation Progress

Last Updated: 2026-02-28

## Completed Work

### Infrastructure
- Added local database stack in `infra/docker-compose.yml`.
- Added DB bootstrap script `infra/initdb/001-enable-pgvector.sql`.
- Added `infra/.env.example` for local DB configuration.

### Backend Foundation (Step 1)
- Scaffolded FastAPI service under `services/api/app`.
- Added core modules:
  - `core/config.py`
  - `core/db.py`
  - `core/errors.py`
  - `core/security.py`
  - `core/auth.py`
- Added SQLAlchemy models for:
  - `users`
  - `user_profile`
  - `auth_session`

### API Endpoints
- Implemented auth:
  - `POST /auth/signup`
  - `POST /auth/login`
  - `POST /auth/logout`
  - `GET /auth/me`
- Implemented profile:
  - `GET /profile`
  - `PUT /profile`

### Database Migrations
- Migrated schema management from ad-hoc SQL files to Alembic.
- Added:
  - `services/api/alembic.ini`
  - `services/api/alembic/env.py`
  - `services/api/alembic/versions/20260228_1700_0001_initial_auth_profile.py`
- Removed legacy migration file:
  - `services/api/migrations/0001_initial.sql`

### Testing
- Added integration tests:
  - `services/api/tests/test_auth.py`
  - `services/api/tests/test_profile.py`
- Current status: auth/profile integration tests passing in local venv.

## Next Suggested Slice
- Add rate limiting and brute-force protections on auth endpoints.
- Add logout/session invalidation tests for edge cases (expired and replayed tokens).
- Start nutrition module baseline with typed plan models and CRUD skeleton.
