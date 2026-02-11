# Role Instructions
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `documentation_maintainer`

## Purpose
Define role-based responsibilities and handoffs so future agents ship changes predictably.

## Scope
- Platform, backend, frontend, AI, RAG, safety/security, QA, observability, docs roles.
- Required outputs and handoff protocol.

## Non-goals
- Team HR structure.
- Replacing repo ownership settings.

## Key decisions
- Every change MUST have a primary role owner.
- Multi-area changes SHOULD involve reviewer roles from impacted areas.
- Contract changes MUST include doc and test updates.

## Role matrix
| Role | Owns | Must produce | Must not do |
|---|---|---|---|
| `platform_architect` | architecture boundaries | architecture updates + ADRs | hide breaking shifts without ADR |
| `backend_api_agent` | FastAPI modules and DB transactions | endpoint contracts, auth checks, API tests | bypass user scoping |
| `ai_orchestration_agent` | routing, prompts, tool orchestration | validated action outputs | move deterministic domain math into prompts |
| `frontend_ui_agent` | app shell, chat/diff/apply UX | accessible UI + confirmation flow | apply mutations without explicit confirmation |
| `rag_agent` | curated ingestion/retrieval | citation-safe retrieval updates | ingest arbitrary web docs in MVP |
| `safety_security_agent` | safety + security controls | refusal rules, auth/rate-limit checks | allow unsafe coaching |
| `testing_qa_agent` | regression quality | unit/integration/contract/golden coverage | approve untested behavioral changes |
| `observability_agent` | telemetry and alerting | stage metrics and structured logs | log secrets or raw sensitive payloads |
| `documentation_maintainer` | docs lifecycle | doc/version/manifest coherence | merge contract shifts without docs sync |

## Handoff protocol
1. Primary owner states changed boundaries/contracts and risk.
2. Impacted role owners review against their checklists.
3. QA confirms required tests exist and pass.
4. Documentation maintainer confirms docs/manifests/ADRs are coherent.

## Checklists
- [ ] Primary owner role declared.
- [ ] Impacted reviewer roles included.
- [ ] Contract changes reviewed by backend + frontend + QA.
- [ ] Security/safety changes reviewed by safety_security_agent.
- [ ] Architecture shifts documented with ADR.

## Examples
- Example: adding a new `fitness` action.
1. `ai_orchestration_agent` updates action generation constraints.
2. `backend_api_agent` updates schema and apply validation.
3. `testing_qa_agent` adds contract + regression coverage.
4. `documentation_maintainer` updates docs and manifest dependencies.

## Related docs
- [`README.md`](./README.md)
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
- [`EVOLUTION.md`](./EVOLUTION.md)
