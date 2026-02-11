# Contract and Diff Integrity Skill

1. **Skill Name**
- `contract-diff-integrity`

2. **Purpose**
Enforce stable, testable REST/SSE/action/diff contracts so frontend, backend, and orchestration behavior stays interoperable and safe across iterative changes.

3. **Scope**
In-scope items:
- Endpoint, request, response, and error-shape governance.
- SSE event taxonomy, payload shape, and ordering expectations.
- Action envelope schema strictness by domain.
- Diff semantics, apply idempotency, and transactional failure behavior.

Out-of-scope items:
- Generated OpenAPI artifacts.
- ORM or database implementation internals.

4. **Inputs & Preconditions**
Required inputs:
- `agents/CONTRACTS.md`
- `agents/BACKEND_API.md`
- `agents/FRONTEND_UI.md`
- Domain action schema definitions.

Assumptions:
- Domain values are limited to `nutrition`, `fitness`, `health`.
- Frontend assembles canonical response envelope from SSE stream.

Constraints:
- Mutations require explicit confirmation.
- Apply endpoint must be transactional and idempotent.

5. **Definitions**
- `Action envelope`: Typed, versioned mutation proposal payload sent to frontend.
- `Plan diff`: Deterministic before/after impact preview for proposed mutations.
- `Idempotency key`: Client-provided key preventing duplicate applies.

6. **Principles & Policies (Normative)**
- MUST set `requires_confirmation=true` by default for mutations. Source: `agents/CONTRACTS.md#Key decisions`
- MUST compute backend `plan_diff` preview for mutable proposals. Source: `agents/CONTRACTS.md#Key decisions`
- MUST execute `/actions/{domain}/apply` as all-or-nothing transaction. Source: `agents/CONTRACTS.md#Key decisions`
- MUST require idempotency keys and enforce replay/conflict behavior. Source: `agents/CONTRACTS.md#Idempotency policy`
- MUST validate actions with strict discriminated unions and reject unknown fields. Source: `agents/CONTRACTS.md#Action envelope spec`
- MUST ensure diff paths are JSON Pointer and ops in `{add,remove,replace}`. Source: `agents/CONTRACTS.md#Plan diff structure`

Conflicts:
- No direct conflict; ambiguity exists on allowed SSE event interleaving under streaming backpressure and should be explicitly tested.

7. **Standard Operating Procedure (SOP)**
1. Identify contract surface impacted (REST route, SSE event, action schema, diff schema, apply behavior).
2. Update canonical contract doc examples and normative rules first.
3. Implement/adjust validators to match strict schema requirements.
4. Add or update contract tests for event shape/order and error contract behavior.
5. Validate idempotency and transactional rollback using integration tests.
6. Stop if any contract change lacks synchronized frontend/backend/test updates.

Fast path:
- Additive non-breaking payload field with backward compatibility.
- Update examples, schema validators, and additive tests only.

Full compliance path:
- Breaking event shape/schema/endpoint semantics.
- Create ADR, migration notes, versioned contract update, and full regression suite.

8. **Checklists**
Pre-flight checklist:
- [ ] Impacted contract surfaces listed.
- [ ] Backward compatibility status assessed.

Execution checklist:
- [ ] Contract examples and schema definitions updated.
- [ ] Idempotency and transactional behavior validated.

Review checklist:
- [ ] SSE event shape/order tests pass.
- [ ] Frontend rendering compatibility confirmed for changed diff/actions.

Release/Completion checklist:
- [ ] Breaking changes have ADR and migration guidance.
- [ ] Error contract and failure details are still structured.

9. **Deliverables & Artifacts**
- Updated `agents/CONTRACTS.md` sections and examples.
- Contract-test evidence for REST/SSE/actions/diff (`contract-test-report.md` or CI artifacts).
- Apply idempotency/rollback test evidence with action-level failure details.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "requires_confirmation|plan_diff|idempotency_key|all-or-nothing" agents/CONTRACTS.md`
- `rg -n "assistant_token|proposed_actions|plan_diff|done" agents/CONTRACTS.md`
- `rg -n "contract-diff-integrity" agents/skills/CONTRACTS.skill.md`

Pass criteria:
- Every contract mutation is reflected in docs, validators, and tests.
- Apply semantics prove transactional integrity and idempotency behavior.

Fail criteria:
- Schema allows unknown fields or inconsistent domain payloads.
- SSE/event changes ship without compatibility and ordering tests.

11. **Failure Modes & Recovery**
- Failure mode: Frontend/backend drift on SSE payload shape.
  Detection: integration/contract tests fail on event decoding.
  Recovery: align canonical examples and regenerate validators/tests.
- Failure mode: Duplicate apply due to missing idempotency persistence.
  Detection: repeated client retry causes duplicate mutations.
  Recovery: enforce `(user_id, domain, plan_id, key, payload_hash)` policy and replay semantics.

12. **Security, Privacy, Compliance**
- Applicable requirements: strict boundary validation, transactional integrity, auditable mutation operations.
- Enforcement in this skill: mandates idempotency, structured failures, and safe error envelopes.
- Never do:
  - Introduce implicit mutation behavior without confirmation flag.
  - Return ambiguous error payloads that hide per-action failure reasons.

13. **Examples**
Happy path:
1. Assistant proposes `adjust_volume` action.
2. Backend emits deterministic diff and `requires_confirmation=true`.
3. Apply request with idempotency key commits once and returns stable response.

Edge case:
1. Retry uses same idempotency key with modified payload.
2. Backend returns `409` conflict per policy.
3. No mutation occurs and structured error details are returned.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/CONTRACTS.md`.
