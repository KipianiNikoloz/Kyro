# Application Security Controls Skill

1. **Skill Name**
- `application-security-controls`

2. **Purpose**
Enforce concrete authentication, authorization, validation, logging, and data-protection requirements so the platform remains secure under normal and adversarial usage.

3. **Scope**
In-scope items:
- Auth/session/JWT controls and logout invalidation.
- Password security and abuse protection.
- Tenant isolation, input validation, SQL/SSE safety.
- Apply integrity, auditability, and secret management.

Out-of-scope items:
- Full compliance framework documentation.
- Organizational security policy beyond repository scope.

4. **Inputs & Preconditions**
Required inputs:
- `agents/SECURITY.md`
- `agents/BACKEND_API.md`
- `agents/CONTRACTS.md`
- Security-relevant code/config changes.

Assumptions:
- Protected endpoints use authenticated context.
- Password hashing library supports strong parameterization.

Constraints:
- User-scoped endpoint ownership checks are mandatory.
- Logs must redact secrets and minimize PII.

5. **Definitions**
- `Tenant isolation`: Strict user scoping preventing cross-user data access.
- `Boundary validation`: Strict schema checks at API entry points.
- `Apply integrity`: Transactional, idempotent, auditable mutation execution.

6. **Principles & Policies (Normative)**
- MUST enforce ownership checks on every user-scoped endpoint. Source: `agents/SECURITY.md#Key decisions`
- MUST hash passwords securely (Argon2id recommended) and never log plaintext credentials. Source: `agents/SECURITY.md#Passwords and brute-force protection`
- MUST rate-limit signup/login and SHOULD apply backoff/lockout controls. Source: `agents/SECURITY.md#Passwords and brute-force protection`
- MUST use strict Pydantic validation and reject unknown action fields. Source: `agents/SECURITY.md#Input validation`
- MUST use parameterized SQL access; MUST NOT concatenate SQL strings. Source: `agents/SECURITY.md#SQL injection protections`
- MUST authenticate SSE streams and prevent cross-user leakage. Source: `agents/SECURITY.md#SSE security`
- MUST enforce transactional + idempotent + auditable apply behavior. Source: `agents/SECURITY.md#Action apply integrity`

Conflicts:
- No direct conflict; ambiguity exists on 403 vs 404 response preference for unauthorized resource access.

7. **Standard Operating Procedure (SOP)**
1. Classify security impact (auth, authorization, validation, logging, data access, apply path).
2. Validate controls at boundaries: auth required, ownership checks, payload validation limits.
3. Verify storage/query safety: parameterized queries, no secret persistence, curated-only RAG ingestion.
4. Validate runtime protections: rate limits, SSE isolation, transactional idempotent apply, audit logs.
5. Run security-focused negative-path tests.
6. Stop if any user-scoped access path lacks ownership enforcement.

Fast path:
- Narrow non-auth behavior change with no boundary impact.
- Reconfirm unchanged security controls and rerun relevant negative tests.

Full compliance path:
- Changes touching auth/session/scoping/apply/RAG ingestion paths.
- Execute full security checklist and include targeted tests/log evidence.

8. **Checklists**
Pre-flight checklist:
- [ ] Security impact area identified.
- [ ] Sensitive data flow mapped.

Execution checklist:
- [ ] Ownership checks and validation limits enforced.
- [ ] Auth/rate-limit/session and SSE isolation controls verified.

Review checklist:
- [ ] SQL paths are parameterized.
- [ ] Logs are secret-safe and PII-minimized.

Release/Completion checklist:
- [ ] Apply endpoint remains transactional, auditable, and idempotent.
- [ ] Security negative-path tests pass.

9. **Deliverables & Artifacts**
- Security impact note: affected controls and mitigations.
- Test evidence: auth abuse, tenant isolation, malformed input rejection, SSE isolation.
- Audit/logging evidence confirming no secret leakage.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Security requirements|Authorization and tenant isolation|Action apply integrity" agents/SECURITY.md`
- `rg -n "MUST|MUST NOT|SHOULD" agents/SECURITY.md`
- `rg -n "application-security-controls" agents/skills/SECURITY.skill.md`

Pass criteria:
- All relevant mandatory controls are implemented and tested.
- No secret/PII leakage appears in logs or responses.

Fail criteria:
- Cross-tenant access path exists.
- Boundary validation accepts unknown/malformed critical fields.

11. **Failure Modes & Recovery**
- Failure mode: endpoint validates auth token but skips resource ownership check.
  Detection: cross-tenant request can retrieve or mutate data.
  Recovery: enforce scoped query filters and add forbidden/not-found tests.
- Failure mode: idempotency key accepted but not bound to payload hash.
  Detection: same key with different payload mutates state.
  Recovery: persist key+payload hash and return conflict on mismatch.

12. **Security, Privacy, Compliance**
- Applicable requirements: secure auth, least privilege, secret hygiene, auditable mutations.
- Enforcement in this skill: mandates technical controls and evidence for each area.
- Never do:
  - Log credentials, tokens, or secret material.
  - Allow unauthenticated or unscoped access to user resources.

13. **Examples**
Happy path:
1. Backend adds new plan export route.
2. Agent enforces auth, ownership checks, payload limits, and parameterized queries.
3. Security tests verify no cross-user export and no sensitive logging.

Edge case:
1. RAG ingest script attempts to import arbitrary external URL content.
2. Skill blocks change due to curated-only MVP policy.
3. Team constrains ingestion to approved in-repo content paths.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/SECURITY.md`.
