# Evolution Playbook for /agents
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `documentation_maintainer`

## Purpose
Define how `/agents` stays correct as requirements and architecture evolve.

## Scope
- Versioning rules.
- Update workflow.
- ADR process.
- Manifest maintenance.

## Non-goals
- Heavy governance process for trivial text edits.

## Key decisions
- `/agents` is a living system and must be updated with behavior/contract changes.
- Architecture/contract/security boundary changes require ADR.
- `MANIFEST.yaml` is the index and must be kept current.

## Versioning scheme
Folder level:
- `docs_version` in [`MANIFEST.yaml`](./MANIFEST.yaml)

Per-file header fields:
- `Version`
- `Last Updated`
- `Owner Role`

Version bumps:
- PATCH: clarifications/non-behavioral edits.
- MINOR: additive requirements/contracts/docs.
- MAJOR: breaking policy/contract shifts.

## Update workflow
1. Identify impacted docs via [`MANIFEST.yaml`](./MANIFEST.yaml) dependencies.
2. Draft change summary and risk.
3. Create ADR from [`templates/ADR_TEMPLATE.md`](./templates/ADR_TEMPLATE.md) if required.
4. Update all impacted docs in one change.
5. Update version headers and `docs_version` as needed.
6. Run [`templates/PR_CHECKLIST.md`](./templates/PR_CHECKLIST.md).

## ADR process
- ADR files live in `agents/decisions/`.
- Naming: `ADR-YYYYMMDD-short-title.md`.
- Status lifecycle: Proposed -> Accepted -> Superseded/Rejected.

ADR required when:
- Breaking API contract.
- Safety boundary changes.
- Breaking data model change.
- Significant architecture boundary shift.

## Extensibility guidance
### Splitting modular monolith later
- Preserve public contracts first.
- Introduce service boundaries behind existing interfaces.
- Capture migration/rollback in ADR.

### Adding new tools/action schemas
- Extend tool registry in [`MANIFEST.yaml`](./MANIFEST.yaml).
- Update action schema/examples in [`CONTRACTS.md`](./CONTRACTS.md).
- Update orchestration boundaries and tests.

### Updating RAG safely
- Keep citation object backward-compatible.
- Preserve `doc_id` and source path semantics.
- Re-run retrieval/citation regression tests.

## Checklists
- [ ] Impacted docs identified and updated.
- [ ] ADR created when required.
- [ ] Version headers and manifest updated.
- [ ] Cross-links validated.
- [ ] PR checklist completed.

## Examples
- Example: add reranking to retrieval.
1. Create ADR with rationale and risks.
2. Update [`RAG.md`](./RAG.md) retrieval section.
3. Verify citation output compatibility in [`CONTRACTS.md`](./CONTRACTS.md).
4. Add regression coverage in [`TESTING_QA.md`](./TESTING_QA.md).

## Related docs
- [`MANIFEST.yaml`](./MANIFEST.yaml)
- [`README.md`](./README.md)
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`templates/ADR_TEMPLATE.md`](./templates/ADR_TEMPLATE.md)
- [`templates/PR_CHECKLIST.md`](./templates/PR_CHECKLIST.md)
