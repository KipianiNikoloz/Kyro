# Agents Operating Manual
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `documentation_maintainer`

## Purpose
`/agents` is the living operating manual for building and maintaining the Kyro MVP safely, consistently, and with stable contracts.

## Scope
- Source-of-truth architecture and boundaries.
- API, SSE, action envelope, and plan diff contracts.
- Security, testing, UI/UX, and coding standards.
- Role-based delivery responsibilities.
- Change management and ADR process.

## Non-goals
- Implementing product features.
- Replacing code-level docstrings.
- Forcing a single vendor across stack choices.

## Key decisions
- [`ARCHITECTURE.md`](./ARCHITECTURE.md) is the architecture source of truth.
- [`CONTRACTS.md`](./CONTRACTS.md) is the interface and behavior source of truth.
- Chat is not plain text. Agents propose typed actions and users must confirm before mutation.
- Backend computes plan diffs; frontend previews diffs and applies transactionally.
- Security and safety are default-on requirements.

## How to use this folder
1. Read [`MANIFEST.yaml`](./MANIFEST.yaml) for index, owners, and dependencies.
2. Read [`ROLES.md`](./ROLES.md) to select the active role(s).
3. Read [`ARCHITECTURE.md`](./ARCHITECTURE.md), then relevant domain docs.
4. Implement using [`CODING_STANDARDS.md`](./CODING_STANDARDS.md), [`SECURITY.md`](./SECURITY.md), and [`TESTING_QA.md`](./TESTING_QA.md).
5. Validate with [`templates/PR_CHECKLIST.md`](./templates/PR_CHECKLIST.md).
6. If contracts/architecture change, follow [`EVOLUTION.md`](./EVOLUTION.md) and add ADR from [`templates/ADR_TEMPLATE.md`](./templates/ADR_TEMPLATE.md).

## Document map
| File | Purpose |
|---|---|
| [`MANIFEST.yaml`](./MANIFEST.yaml) | Machine-readable doc index, owners, dependencies |
| [`ROLES.md`](./ROLES.md) | Role-based responsibilities and handoffs |
| [`ARCHITECTURE.md`](./ARCHITECTURE.md) | Canonical MVP architecture and boundaries |
| [`CONTRACTS.md`](./CONTRACTS.md) | API/SSE/action/diff contracts |
| [`DATA_MODEL.md`](./DATA_MODEL.md) | DB schema and JSON conventions |
| [`RAG.md`](./RAG.md) | Curated content ingestion/retrieval/citations |
| [`SAFETY.md`](./SAFETY.md) | Wellness safety boundary and refusal policy |
| [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md) | Agent/tool/module boundaries |
| [`FRONTEND_UI.md`](./FRONTEND_UI.md) | UI architecture and quality bar |
| [`BACKEND_API.md`](./BACKEND_API.md) | FastAPI module and endpoint implementation guide |
| [`CODING_STANDARDS.md`](./CODING_STANDARDS.md) | Python and TypeScript standards |
| [`TESTING_QA.md`](./TESTING_QA.md) | Required tests and regression strategy |
| [`SECURITY.md`](./SECURITY.md) | Security controls and checklists |
| [`OBSERVABILITY.md`](./OBSERVABILITY.md) | Metrics/logging/tracing/evaluation |
| [`EVOLUTION.md`](./EVOLUTION.md) | How docs evolve safely |
| [`templates/ADR_TEMPLATE.md`](./templates/ADR_TEMPLATE.md) | ADR template |
| [`templates/PR_CHECKLIST.md`](./templates/PR_CHECKLIST.md) | PR Definition of Done |
| [`decisions/README.md`](./decisions/README.md) | ADR storage process |

## Checklists
- [ ] Confirm affected domain (`nutrition`, `fitness`, `health`, platform).
- [ ] Confirm impacted contracts in [`CONTRACTS.md`](./CONTRACTS.md).
- [ ] Confirm impacted schema in [`DATA_MODEL.md`](./DATA_MODEL.md).
- [ ] Apply security controls in [`SECURITY.md`](./SECURITY.md).
- [ ] Add/update tests in [`TESTING_QA.md`](./TESTING_QA.md).
- [ ] Update docs and ADRs per [`EVOLUTION.md`](./EVOLUTION.md).

## Examples
- Example: adding a new action type.
1. Update schema + examples in [`CONTRACTS.md`](./CONTRACTS.md).
2. Update persistence notes in [`DATA_MODEL.md`](./DATA_MODEL.md) if needed.
3. Update orchestration boundaries in [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md).
4. Add tests per [`TESTING_QA.md`](./TESTING_QA.md).
5. Add ADR in [`decisions/`](./decisions/README.md).
