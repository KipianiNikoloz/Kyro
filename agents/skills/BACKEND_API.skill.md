# Backend API Delivery Skill

1. **Skill Name**
- `backend-api-delivery`

2. **Purpose**
Guide implementation and review of FastAPI endpoints and module boundaries so backend behavior remains secure, contract-aligned, transactional, and observable.

3. **Scope**
In-scope items:
- Modular monolith package boundaries.
- Endpoint responsibilities and request handling rules.
- Error contract/status behavior.
- Definition-of-done requirements for endpoint changes.

Out-of-scope items:
- Infrastructure deployment topology.
- Distributed transaction or service mesh designs.

4. **Inputs & Preconditions**
Required inputs:
- `agents/BACKEND_API.md`
- `agents/CONTRACTS.md`
- `agents/SECURITY.md`
- Endpoint diff and associated tests.

Assumptions:
- API routes remain within single FastAPI service.
- Pydantic models define request/response validation.

Constraints:
- User ownership checks are mandatory on user-scoped endpoints.
- Chat endpoint cannot directly mutate plans.

5. **Definitions**
- `Module boundary`: Allowed dependency direction between `core`, `modules`, and `ai` layers.
- `Transactional apply`: All actions applied atomically or rolled back.
- `Structured error contract`: Consistent `error.code/message/details` payload.

6. **Principles & Policies (Normative)**
- MUST keep single FastAPI service with clear module boundaries. Source: `agents/BACKEND_API.md#Key decisions`
- MUST enforce user ownership checks on domain endpoints. Source: `agents/BACKEND_API.md#Key decisions`
- MUST keep chat endpoint proposal-only and non-mutating. Source: `agents/BACKEND_API.md#Key decisions`
- MUST use apply endpoint as only mutation execution path. Source: `agents/BACKEND_API.md#Key decisions`
- MUST validate schema/ownership/constraints and run apply in single transaction with audit log. Source: `agents/BACKEND_API.md#Actions apply`
- SHOULD return documented status codes and structured error payloads. Source: `agents/BACKEND_API.md#Error contract`

Conflicts:
- No direct conflict; minor ambiguity exists on `404` vs `403` tenant miss behavior and should be standardized per endpoint test suite.

7. **Standard Operating Procedure (SOP)**
1. Classify endpoint change (auth/profile/domain/chat/actions/rag).
2. Validate module dependency direction and ownership scope.
3. Update request/response schemas and keep error contract consistent.
4. Implement transactional guarantees and idempotency for apply-related logic.
5. Add integration/contract tests and structured logging fields.
6. Stop if endpoint behavior diverges from canonical contracts without coordinated updates.

Fast path:
- Additive endpoint behavior with unchanged core semantics.
- Update schemas/tests/logging with backward compatibility retained.

Full compliance path:
- Contract or apply-semantic change.
- Update contracts, security, tests, and ADR/migration docs as required.

8. **Checklists**
Pre-flight checklist:
- [ ] Affected endpoint responsibilities identified.
- [ ] Ownership and auth implications reviewed.

Execution checklist:
- [ ] Pydantic validation and structured errors implemented.
- [ ] Transactional/audit/idempotency controls applied where relevant.

Review checklist:
- [ ] Integration and contract tests cover positive and negative paths.
- [ ] Logging fields are structured and secret-safe.

Release/Completion checklist:
- [ ] DoD checklist from source doc is satisfied.
- [ ] Backward compatibility or migration path documented.

9. **Deliverables & Artifacts**
- Updated endpoint contract references and behavior notes.
- Integration/contract test evidence by endpoint class.
- Apply transaction/audit trace evidence for mutation-related changes.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Key decisions|Actions apply|Error contract|Definition of Done" agents/BACKEND_API.md`
- `rg -n "MUST run as a single transaction|MUST write audit log" agents/BACKEND_API.md`
- `rg -n "backend-api-delivery" agents/skills/BACKEND_API.skill.md`

Pass criteria:
- Endpoint change includes validation, ownership checks, and tests.
- Mutation behavior remains confined to apply path with transaction + audit.

Fail criteria:
- Chat or other endpoint can mutate plan state directly.
- Error contract drifts from documented structure/status policy.

11. **Failure Modes & Recovery**
- Failure mode: Endpoint validates auth but not resource ownership.
  Detection: cross-user access succeeds in integration test.
  Recovery: enforce scoped queries and add negative tests.
- Failure mode: apply partially commits on multi-action failure.
  Detection: state delta observed after failing action.
  Recovery: enforce transaction rollback and add failure-path integration coverage.

12. **Security, Privacy, Compliance**
- Applicable requirements: auth, authorization, idempotency, audit logging, secret-safe telemetry.
- Enforcement in this skill: ownership checks and structured secure error/log requirements.
- Never do:
  - Accept user-scoped IDs without ownership validation.
  - Emit raw sensitive payloads in logs or error details.

13. **Examples**
Happy path:
1. Add new health endpoint payload field.
2. Backend updates Pydantic schema, response examples, and integration tests.
3. Security and contract docs remain aligned; DoD passes.

Edge case:
1. Performance fix proposes direct mutation in chat path.
2. Skill rejects change as boundary violation.
3. Team moves mutation to apply endpoint with transaction and audit log.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/BACKEND_API.md`.
