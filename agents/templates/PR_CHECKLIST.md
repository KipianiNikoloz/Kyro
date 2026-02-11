# PR Checklist (Agents Manual Aligned)
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `documentation_maintainer`

## Purpose
Provide a single merge gate aligned with architecture, contracts, security, testing, and UX requirements.

## Scope
- Applies to feature, bugfix, refactor, and docs changes affecting MVP behavior.

## Non-goals
- Replacing reviewer judgment.

## Key decisions
- PRs must pass mandatory checks before merge.
- Contract-impacting changes must update docs and tests.
- Mutation flow must preserve confirmation-before-apply and transactional integrity.

## Checklists
### Core
- [ ] Scope and impacted domains stated.
- [ ] Docs updated and cross-linked.
- [ ] `MANIFEST.yaml` updated if dependencies changed.
- [ ] Version headers updated in changed docs.

### Architecture/contracts
- [ ] Aligns with [`../ARCHITECTURE.md`](../ARCHITECTURE.md).
- [ ] Contract changes reflected in [`../CONTRACTS.md`](../CONTRACTS.md).
- [ ] Confirmation -> diff preview -> apply flow preserved.
- [ ] ADR added for breaking changes.

### Backend/API
- [ ] Validation and structured errors are explicit.
- [ ] Authorization and user scoping enforced.
- [ ] Apply remains transactional and idempotent.

### Frontend/UI
- [ ] Clear hierarchy: profile panel, plan editor, chat panel.
- [ ] Diff preview is understandable and safe.
- [ ] Loading/empty/error states handled.
- [ ] Accessibility checks completed.

### AI/RAG/safety
- [ ] Agent/tool/module boundaries respected.
- [ ] RAG remains curated-only, citations work.
- [ ] Safety mode behavior validated.

### Security
- [ ] No secrets in logs.
- [ ] Auth/session controls reviewed.
- [ ] Rate limiting considered where relevant.
- [ ] SSE auth isolation validated.

### Testing/CI
- [ ] Unit tests added/updated.
- [ ] Integration tests added/updated.
- [ ] Contract/SSE tests added/updated.
- [ ] Golden conversation tests updated where orchestration changed.
- [ ] Lint + typecheck + tests pass.

### Observability
- [ ] Added/changed paths emit useful metrics/logs.
- [ ] New failure modes have actionable telemetry.

## Examples
- Example contract-impacting PR:
1. Update action schema.
2. Update contracts + tests docs.
3. Add/adjust integration and contract tests.
4. Add ADR if breaking.

## Related docs
- [`../README.md`](../README.md)
- [`../CODING_STANDARDS.md`](../CODING_STANDARDS.md)
- [`../SECURITY.md`](../SECURITY.md)
- [`../TESTING_QA.md`](../TESTING_QA.md)
- [`../EVOLUTION.md`](../EVOLUTION.md)
