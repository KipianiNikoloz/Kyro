# Decision Log Directory
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `documentation_maintainer`

## Purpose
Define how ADR files are stored and maintained.

## Scope
- ADR naming convention.
- Lifecycle status tracking.
- Required cross-links to impacted docs.

## Non-goals
- Capturing every minor implementation decision.

## Key decisions
- ADRs MUST live in `agents/decisions/`.
- ADR filename format MUST be `ADR-YYYYMMDD-short-title.md`.
- ADRs MUST link impacted contracts/docs and migration notes.

## Process
1. Copy [`../templates/ADR_TEMPLATE.md`](../templates/ADR_TEMPLATE.md).
2. Create `ADR-YYYYMMDD-short-title.md`.
3. Set status (`Proposed`, then `Accepted` when approved).
4. Mark superseded ADRs and link replacements.

## Checklists
- [ ] Naming convention respected.
- [ ] Status and owner fields set.
- [ ] Impacts and migration notes documented.
- [ ] Related docs linked.

## Examples
- Example filename: `ADR-20260210-action-apply-idempotency.md`

## Related docs
- [`../EVOLUTION.md`](../EVOLUTION.md)
- [`../ARCHITECTURE.md`](../ARCHITECTURE.md)
- [`../CONTRACTS.md`](../CONTRACTS.md)
