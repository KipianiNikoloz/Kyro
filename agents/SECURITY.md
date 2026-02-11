# Security Requirements and Checklist
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `safety_security_agent`

## Purpose
Define concrete security requirements for auth, authorization, validation, logging, and data protection.

## Scope
- Authentication/session/JWT handling.
- Password storage and abuse protection.
- Multi-tenant isolation and input validation.
- SQL and SSE safety.
- Action apply integrity and audit.
- Secret management guidance.

## Non-goals
- Full compliance framework documentation.

## Key decisions
- Every user-scoped endpoint MUST enforce ownership checks.
- Passwords MUST be securely hashed (Argon2id recommended).
- Auth endpoints MUST be rate-limited.
- Input validation MUST occur at boundaries.
- Logs MUST exclude secrets and minimize PII.
- RAG ingestion remains curated-only in MVP.

## Security requirements
### Authentication/session/JWT
- MUST enforce authenticated access to protected endpoints.
- SHOULD use secure cookies (`HttpOnly`, `Secure`, `SameSite`) when cookie-based sessions are used.
- MUST support logout/session invalidation.

### Passwords and brute-force protection
- MUST hash passwords (Argon2id recommended, bcrypt acceptable with strong params).
- MUST never log plaintext credentials.
- MUST rate-limit signup/login by IP and account identifier.
- SHOULD apply temporary lockout/backoff on repeated failures.

### Authorization and tenant isolation
- MUST scope profile/plan/chat/actions by authenticated `user_id`.
- MUST validate ownership for `plan_id` and `conversation_id`.
- MUST block cross-tenant access attempts safely (`403/404`).

### Input validation
- MUST use strict Pydantic models on API boundaries.
- SHOULD validate client payloads in TypeScript.
- MUST reject unknown/invalid action fields.
- MUST enforce payload size/length limits.

### SQL injection protections
- MUST use parameterized queries or ORM bindings.
- MUST avoid string-concatenated SQL.

### RAG safety
- MUST ingest curated docs only.
- MUST reject arbitrary web ingestion in MVP.
- MUST validate doc metadata and domain before indexing.

### Logging safety
- MUST never log secrets/tokens/password hashes.
- MUST minimize PII fields and redact where possible.

### SSE security
- MUST authenticate stream requests.
- MUST verify ownership before streaming conversation context.
- MUST prevent stream cross-user leakage.

### Action apply integrity
- MUST enforce transactional all-or-nothing apply.
- MUST log audit record with actor, plan, domain, timestamp, action payload summary.
- MUST support idempotency keys to prevent duplicate mutation.

### Secret management
- MUST load secrets from environment/secret manager.
- MUST not commit secrets to source control.
- SHOULD rotate secrets by policy.

## Checklists
- [ ] Auth/session controls and negative-path tests exist.
- [ ] Password hashing and rate limiting configured.
- [ ] Ownership checks enforced for all user-scoped endpoints.
- [ ] Validation rejects malformed payloads.
- [ ] SQL access path is parameterized.
- [ ] SSE streams are auth-scoped and isolated.
- [ ] Apply endpoint is transactional + auditable + idempotent.
- [ ] Logs are secret-safe and PII-minimized.

## Examples
- Example scoped query:
```sql
SELECT *
FROM fitness_plan
WHERE id = :plan_id
  AND user_id = :current_user_id;
```

## Related docs
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`SAFETY.md`](./SAFETY.md)
- [`RAG.md`](./RAG.md)
- [`OBSERVABILITY.md`](./OBSERVABILITY.md)
