# Data Model Governance Skill

1. **Skill Name**
- `data-model-governance`

2. **Purpose**
Keep persistence schemas and long-lived JSON payloads stable, deterministic, and backward-compatible so contract behavior and diff computation remain reliable.

3. **Scope**
In-scope items:
- Canonical MVP table definitions and constraints.
- JSON conventions for plan payload structures.
- Migration, compatibility, and backfill policy.
- Audit/idempotency persistence expectations.

Out-of-scope items:
- Full SQL migration implementation.
- Analytics warehouse schema design.

4. **Inputs & Preconditions**
Required inputs:
- `agents/DATA_MODEL.md`
- `agents/CONTRACTS.md`
- DB migration proposal and affected API/tool schemas.

Assumptions:
- PostgreSQL remains system of record with pgvector extension.
- Domain plans persist in dedicated domain tables.

Constraints:
- User ownership and FK integrity must be preserved.
- JSON schemas are versioned and avoid sensitive material.

5. **Definitions**
- `Schema version`: Version marker embedded in long-lived JSON fields for compatibility handling.
- `Deterministic JSON`: Stable key/list ordering and representation for predictable diffs.
- `Backfill`: Data migration process updating existing rows after schema changes.

6. **Principles & Policies (Normative)**
- MUST use PostgreSQL as system of record and pgvector for embeddings. Source: `agents/DATA_MODEL.md#Key decisions`
- MUST version long-lived JSON documents and keep them deterministic. Source: `agents/DATA_MODEL.md#Key decisions`
- MUST write auditable logs and support idempotency in apply path. Source: `agents/DATA_MODEL.md#Key decisions`
- MUST preserve required constraints (unique email, ownership FKs, rag doc/chunk relationships). Source: `agents/DATA_MODEL.md#Required constraints`
- MUST use snake_case keys and avoid secrets in JSON fields. Source: `agents/DATA_MODEL.md#JSON conventions`
- SHOULD prefer additive schema changes and idempotent backfills. Source: `agents/DATA_MODEL.md#Migration policy`

Conflicts:
- No direct conflict; ambiguity exists on exact idempotency table shape because key is marked recommended, not mandatory schema.

7. **Standard Operating Procedure (SOP)**
1. Identify impacted tables/JSON documents and map contract dependencies.
2. Design additive-first schema or JSON update; decide if schema_version bump is required.
3. Define compatibility parser behavior for old and new versions.
4. Specify migration/backfill and rollback steps with idempotent behavior.
5. Update tests for constraints, serialization stability, and backward compatibility.
6. Stop if ownership constraints, audit logging, or compatibility behavior are undefined.

Fast path:
- Add optional JSON field with backward-compatible parser behavior.
- Bump JSON schema version only if semantics require; add compatibility tests.

Full compliance path:
- Breaking table/JSON change.
- Require ADR, migration plan, rollback plan, and expanded integration/contract coverage.

8. **Checklists**
Pre-flight checklist:
- [ ] Impacted tables/JSON fields identified.
- [ ] Constraint and ownership impact analyzed.

Execution checklist:
- [ ] Schema_version and compatibility behavior documented.
- [ ] Migration/backfill and rollback instructions prepared.

Review checklist:
- [ ] Constraint tests and serialization determinism tests pass.
- [ ] Contracts and API docs updated for changed payloads.

Release/Completion checklist:
- [ ] Audit/idempotency behavior remains intact.
- [ ] Regression tests cover old and new schema versions.

9. **Deliverables & Artifacts**
- Updated data model documentation and JSON examples.
- Migration design note (`migration-plan-<date>.md`) with rollback steps.
- Test evidence for FK constraints, compatibility parsing, and deterministic diff behavior.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Canonical tables|Required constraints|JSON conventions|Migration policy" agents/DATA_MODEL.md`
- `rg -n "schema_version|snake_case|idempotent" agents/DATA_MODEL.md`
- `rg -n "data-model-governance" agents/skills/DATA_MODEL.skill.md`

Pass criteria:
- Every changed field/table has documented compatibility and constraint behavior.
- JSON examples validate versioning and deterministic representation.

Fail criteria:
- Breaking schema changes without migration/rollback plan.
- Ownership constraints or audit/idempotency expectations weakened.

11. **Failure Modes & Recovery**
- Failure mode: JSON schema changes without version marker.
  Detection: payload diff introduces new semantics with unchanged schema_version.
  Recovery: introduce version bump and backward parser support.
- Failure mode: migration breaks multi-tenant scoping.
  Detection: tests reveal cross-user row exposure.
  Recovery: reapply FK/where-scope constraints and rerun integration tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: tenant isolation, minimal sensitive storage, auditable mutation history.
- Enforcement in this skill: explicit constraints, no-secrets JSON policy, and apply audit requirements.
- Never do:
  - Store credentials/secrets in JSON fields.
  - Remove ownership FKs or uniqueness constraints without governed migration.

13. **Examples**
Happy path:
1. Add optional `rest_day_notes` to `fitness_plan.program_json`.
2. Update schema to `1.1` with backward parser for `1.0`.
3. Add compatibility and contract tests confirming no regression.

Edge case:
1. Proposed migration renames critical JSON key used in diff paths.
2. Skill flags breaking change and requires migration adapter + ADR.
3. Rollout proceeds only after deterministic diff compatibility tests pass.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/DATA_MODEL.md`.
