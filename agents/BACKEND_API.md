# Backend API Implementation Guide
Version: 1.0.1
Last Updated: 2026-02-28
Owner Role: `backend_api_agent`

## Purpose
Define FastAPI module boundaries, endpoint behavior, and transactional mutation rules.

## Scope
- Modular monolith structure.
- Endpoint responsibilities and dependencies.
- Error handling and endpoint Definition of Done.

## Non-goals
- Infra deployment manifests.
- Service mesh and distributed transaction design.

## Key decisions
- Single FastAPI service with clear module boundaries.
- User ownership checks are mandatory on every domain endpoint.
- Chat endpoint streams and proposes actions; it does not directly mutate plans.
- Apply endpoint is the only action-mutation execution path.

## Module structure
```text
services/api/app/
  main.py
  core/                # config, db, auth, logging
  modules/
    auth/
    profiles/
    nutrition/
    fitness/
    health/
    chat/
    actions/
    rag/
    safety/
  ai/
    agents/
    tools/
    prompts/
```

Dependency rules:
- `modules/*` MAY depend on `core/*`.
- `ai/*` MAY depend on typed service interfaces.
- `modules/*` MUST NOT depend on frontend code.

## Database migrations
- Alembic is the migration system of record for backend schema evolution.
- Migration environment lives under `services/api/alembic/`.
- Revision files MUST be created in `services/api/alembic/versions/`.
- API/schema changes that modify persistence MUST include an Alembic revision and tests.

## Endpoint responsibilities
### Auth
- `POST /auth/signup`
- `POST /auth/login`
- `POST /auth/logout`
- `GET /auth/me`

### Profile
- `GET /profile`
- `PUT /profile`

### Nutrition
- `GET /nutrition/plan`
- `POST /nutrition/plan`
- `PUT /nutrition/plan/{id}`
- `POST /nutrition/plan/{id}/export` (optional later)

### Fitness
- `GET /fitness/plan`
- `POST /fitness/plan`
- `PUT /fitness/plan/{id}`

### Health
- `GET /health/plan`
- `POST /health/plan`
- `PUT /health/plan/{id}`

### Chat
- `POST /chat/{domain}/message`
- Request body: `{conversation_id?, message, context: {plan_id?}}`
- Stream events: `assistant_token`, `citations`, `proposed_actions`, `plan_diff`, `safety_flags`, `error`, `done`

### Actions apply
- `POST /actions/{domain}/apply`
- Request body: `{plan_id, actions[], idempotency_key}`
- MUST validate schema/ownership/constraints.
- MUST run as a single transaction.
- MUST write audit log.

### RAG admin
- `POST /rag/reindex`
- Protected internal endpoint.

## Error contract
```json
{
  "error": {
    "code": "STRING_CODE",
    "message": "Human readable message",
    "details": []
  }
}
```

Recommended statuses:
- `400` invalid request
- `401` unauthenticated
- `403` unauthorized
- `404` not found (including user-scope miss)
- `409` idempotency/state conflict
- `422` validation failure
- `500` unexpected internal error

## Checklists
### Definition of Done: endpoint changes
- [ ] Request/response contract documented in [`CONTRACTS.md`](./CONTRACTS.md).
- [ ] Pydantic validation implemented.
- [ ] User ownership checks implemented and tested.
- [ ] Structured logging added with safe fields.
- [ ] Integration and contract tests added.
- [ ] Backward compatibility or migration plan documented.

## Examples
- Example apply sequence:
1. Validate auth + domain + ownership.
2. Lock plan row in transaction.
3. Validate all actions.
4. Apply all actions or rollback all.
5. Persist `action_log` and commit.

## Related docs
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`DATA_MODEL.md`](./DATA_MODEL.md)
- [`SECURITY.md`](./SECURITY.md)
- [`OBSERVABILITY.md`](./OBSERVABILITY.md)
