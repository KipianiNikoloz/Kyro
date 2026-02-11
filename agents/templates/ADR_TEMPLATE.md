# ADR-YYYYMMDD-short-title
Version: 1.0.0
Last Updated: YYYY-MM-DD
Status: Proposed
Owner Role: `platform_architect`
Related Docs: [`../ARCHITECTURE.md`](../ARCHITECTURE.md), [`../CONTRACTS.md`](../CONTRACTS.md), [`../EVOLUTION.md`](../EVOLUTION.md)

## Purpose
State why this decision is required now.

## Scope
State exactly what parts of the system are affected.

## Non-goals
State what this ADR explicitly does not change.

## Key decisions
- Decision statement 1.
- Decision statement 2.
- Decision statement 3.

## Context
Describe current behavior, constraints, and the problem.

## Decision
Describe the chosen approach in explicit, testable terms.

## Alternatives considered
| Alternative | Why not selected |
|---|---|
| Option A | Reason |
| Option B | Reason |

## Consequences
- Positive outcomes.
- Tradeoffs and risks.
- Operational impact.

## Migration and compatibility
- Backward compatibility impact.
- Migration steps.
- Rollback plan.

## Validation plan
- Required tests.
- Required observability checks.
- Required docs updates.

## Checklists
- [ ] Impacted docs updated.
- [ ] Contracts updated if needed.
- [ ] Security and safety impact reviewed.
- [ ] Tests/regression coverage added.
- [ ] PR checklist completed.
- [ ] ADR status updated after decision.

## Examples
- Example decision:
  - "Require idempotency keys on `/actions/{domain}/apply` to prevent duplicate mutations."

## Related docs
- [`../TESTING_QA.md`](../TESTING_QA.md)
- [`../SECURITY.md`](../SECURITY.md)
