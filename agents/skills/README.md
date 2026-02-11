# Agents Skills Index

This directory contains one production skill module per instruction source in `agents/`, plus shared assets (`skill-template.md`, `skill-map.yml`).

## Skill Index

| Source Instruction | Generated Skill | Purpose | Use When |
|---|---|---|---|
| `agents/README.md` | `agents/skills/README.skill.md` | Operate from the `/agents` manual with correct source-of-truth and dependency order. | Any governed change touching architecture, contracts, safety, testing, or docs process. |
| `agents/MANIFEST.yaml` | `agents/skills/MANIFEST.skill.md` | Maintain machine-readable ownership/dependency/version governance. | Updating doc graph, owners, domains, tools, or docs versioning metadata. |
| `agents/ROLES.md` | `agents/skills/ROLES.skill.md` | Enforce role ownership and multi-role handoffs. | Assigning owners/reviewers and coordinating multi-domain changes. |
| `agents/EVOLUTION.md` | `agents/skills/EVOLUTION.skill.md` | Apply documentation evolution workflow and semantic versioning rules. | Any behavior/contract/security/architecture change affecting docs lifecycle. |
| `agents/decisions/README.md` | `agents/skills/README-decisions.skill.md` | Manage ADR storage, naming, status lifecycle, and cross-linking. | Creating/superseding ADRs and maintaining decision traceability. |
| `agents/templates/ADR_TEMPLATE.md` | `agents/skills/ADR_TEMPLATE.skill.md` | Produce complete, testable ADRs from template structure. | Authoring a new ADR for governed architectural/contract decisions. |
| `agents/templates/PR_CHECKLIST.md` | `agents/skills/PR_CHECKLIST.skill.md` | Enforce merge gate compliance across all quality dimensions. | Final pre-merge validation of any PR affecting MVP behavior. |
| `agents/ARCHITECTURE.md` | `agents/skills/ARCHITECTURE.skill.md` | Preserve architectural boundaries and non-negotiable interaction flow. | Modifying topology, boundaries, or cross-layer responsibilities. |
| `agents/AI_ORCHESTRATION.md` | `agents/skills/AI_ORCHESTRATION.skill.md` | Enforce orchestration/tool/module separation and safety ordering. | Changing routing, prompts, tool calls, or streamed action behavior. |
| `agents/CONTRACTS.md` | `agents/skills/CONTRACTS.skill.md` | Keep REST/SSE/action/diff/apply contracts stable and testable. | Any request/response/schema/event/order/idempotency change. |
| `agents/DATA_MODEL.md` | `agents/skills/DATA_MODEL.skill.md` | Govern table constraints and versioned deterministic JSON schemas. | Schema/JSON migrations, compatibility updates, or persistence changes. |
| `agents/BACKEND_API.md` | `agents/skills/BACKEND_API.skill.md` | Enforce endpoint boundaries, validation, authz, and transaction rules. | Backend endpoint/module changes. |
| `agents/FRONTEND_UI.md` | `agents/skills/FRONTEND_UI.skill.md` | Ensure safe, accessible, confirmation-gated UI behavior. | Changes to app shell, SSE rendering, diff preview, apply flow, or UX states. |
| `agents/CODING_STANDARDS.md` | `agents/skills/CODING_STANDARDS.skill.md` | Apply Python/TypeScript readability, typing, determinism, and quality standards. | Any code change requiring style, typing, validation, and maintainability gates. |
| `agents/TESTING_QA.md` | `agents/skills/TESTING_QA.skill.md` | Enforce required test matrix and regression requirements. | Designing/updating tests or validating DoD for behavior changes. |
| `agents/SECURITY.md` | `agents/skills/SECURITY.skill.md` | Enforce auth, authorization, validation, SSE, apply integrity, and secret hygiene controls. | Security-sensitive backend/orchestration/data flow changes. |
| `agents/SAFETY.md` | `agents/skills/SAFETY.skill.md` | Apply wellness-only boundaries, refusal modes, and mutating-tool restrictions. | Handling potentially unsafe user content or safety policy updates. |
| `agents/RAG.md` | `agents/skills/RAG.skill.md` | Operate curated ingestion/retrieval/citation pipeline safely. | Content ingestion, retrieval logic, citation behavior, or reindex changes. |
| `agents/OBSERVABILITY.md` | `agents/skills/OBSERVABILITY.skill.md` | Enforce telemetry, tracing, and alert baseline requirements. | Introducing/altering pipelines, failure modes, or monitoring coverage. |

## Source Inventory (Discovery Record)

### `agents/README.md`
- Title: `Agents Operating Manual`
- Type: `md`
- Requires:
- Treat `ARCHITECTURE.md` and `CONTRACTS.md` as split source-of-truth.
- Preserve typed action + diff + confirmation apply model.
- Use manifest/roles/docs in prescribed order before implementation.
- Enforce checklists across domain, contracts, schema, security, tests, and ADRs.

### `agents/MANIFEST.yaml`
- Title: `MANIFEST` (no markdown heading; YAML root metadata)
- Type: `yaml`
- Requires:
- Maintain document index, ownership, and dependency map.
- Keep `docs_version`, `last_updated`, and path validity current.
- Enforce change-control requirements for contract/architecture updates.
- Maintain domains/tool registry and CI/tooling minimum recommendations.

### `agents/ROLES.md`
- Title: `Role Instructions`
- Type: `md`
- Requires:
- Declare one primary role owner for every change.
- Include impacted reviewer roles for multi-area changes.
- Enforce documented handoff protocol and role-specific boundaries.
- Require docs and test updates for contract changes.

### `agents/EVOLUTION.md`
- Title: `Evolution Playbook for /agents`
- Type: `md`
- Requires:
- Keep `/agents` synchronized with behavior and contract changes.
- Apply semantic versioning policy for docs updates.
- Trigger ADR creation for defined breaking/boundary changes.
- Update dependency-linked docs and run PR checklist.

### `agents/decisions/README.md`
- Title: `Decision Log Directory`
- Type: `md`
- Requires:
- Store ADRs in `agents/decisions/`.
- Enforce filename `ADR-YYYYMMDD-short-title.md`.
- Track ADR lifecycle statuses and supersession links.
- Link impacted docs and migration notes.

### `agents/templates/ADR_TEMPLATE.md`
- Title: `ADR-YYYYMMDD-short-title`
- Type: `md`
- Requires:
- Fill mandatory ADR sections from purpose to validation plan.
- Document explicit decision rationale, alternatives, and consequences.
- Include migration compatibility and rollback steps.
- Complete checklist before ADR status finalization.

### `agents/templates/PR_CHECKLIST.md`
- Title: `PR Checklist (Agents Manual Aligned)`
- Type: `md`
- Requires:
- Satisfy merge gates across architecture/contracts/backend/frontend/AI/security/testing/observability.
- Keep confirmation -> diff -> apply flow intact.
- Update docs/tests/manifest/version headers for impacted changes.
- Require CI checks (`lint`, `typecheck`, `tests`) before merge.

### `agents/ARCHITECTURE.md`
- Title: `MVP Architecture Source of Truth`
- Type: `md`
- Requires:
- Preserve modular monolith boundaries and layer responsibilities.
- Maintain non-negotiable typed-action + diff + confirmation flow.
- Keep deterministic numeric logic in tools, not prompts.
- Keep RAG curated-only and safety boundary enforced.

### `agents/AI_ORCHESTRATION.md`
- Title: `AI Orchestration: Agents, Tools, and Boundaries`
- Type: `md`
- Requires:
- Keep strict boundaries between agents, tools, modules, and orchestrator.
- Run safety gate before mutable tool paths.
- Validate proposed actions against strict schemas.
- Prevent direct mutation from orchestrator.

### `agents/CONTRACTS.md`
- Title: `Contracts: API, SSE, Action Envelope, and Plan Diff`
- Type: `md`
- Requires:
- Require confirmation for mutations and backend-computed diff previews.
- Maintain strict REST/SSE/action/diff schemas and examples.
- Enforce transactional all-or-nothing apply behavior.
- Enforce idempotency key replay/conflict policy.

### `agents/DATA_MODEL.md`
- Title: `Data Model and JSON Conventions`
- Type: `md`
- Requires:
- Maintain canonical tables/constraints and ownership FKs.
- Keep long-lived JSON payloads versioned and deterministic.
- Avoid secrets in JSON fields.
- Use additive-first migrations and idempotent backfills when possible.

### `agents/BACKEND_API.md`
- Title: `Backend API Implementation Guide`
- Type: `md`
- Requires:
- Keep module dependency boundaries clean.
- Enforce user ownership checks and strict validation.
- Restrict mutations to transactional apply endpoint.
- Preserve structured error contract and endpoint DoD gates.

### `agents/FRONTEND_UI.md`
- Title: `Frontend UI and UX Standards`
- Type: `md`
- Requires:
- Preserve clear three-region app shell hierarchy.
- Render SSE outputs, actions, and diff previews safely.
- Require explicit apply confirmation and idempotency key usage.
- Meet accessibility and responsive UX requirements.

### `agents/CODING_STANDARDS.md`
- Title: `Coding Standards (Python + TypeScript)`
- Type: `md`
- Requires:
- Enforce simplicity, explicitness, and strict typing.
- Use Pydantic/runtime validation and structured errors.
- Preserve deterministic behavior where practical.
- Require regression tests for bug fixes and docs for contract changes.

### `agents/TESTING_QA.md`
- Title: `Testing and QA Strategy`
- Type: `md`
- Requires:
- Cover required matrix (tools, integration, contracts, orchestration, frontend).
- Maintain mandatory domain tests and safety gating tests.
- Update golden conversations on orchestration changes.
- Run CI minimum checks and block untested behavior changes.

### `agents/SECURITY.md`
- Title: `Security Requirements and Checklist`
- Type: `md`
- Requires:
- Enforce auth, tenant isolation, and boundary validation.
- Protect passwords, rate limit auth endpoints, and prevent SQL injection.
- Keep SSE streams scoped and prevent leakage.
- Enforce transactional/idempotent/auditable apply and secret-safe logging.

### `agents/SAFETY.md`
- Title: `Safety Boundary and Refusal Policy`
- Type: `md`
- Requires:
- Restrict product to wellness coaching boundaries.
- Enforce classifier-driven normal/restricted/refusal modes.
- Block mutating actions in non-normal modes.
- Apply hard refusal categories and log safety events.

### `agents/RAG.md`
- Title: `RAG: Curated Content Ingestion and Retrieval`
- Type: `md`
- Requires:
- Ingest only curated in-repo markdown content with required metadata.
- Enforce deterministic chunking and citation-anchor persistence.
- Retrieve with domain and context filters.
- Forbid fabricated citations and protect reindex operations.

### `agents/OBSERVABILITY.md`
- Title: `Observability and Evaluation`
- Type: `md`
- Requires:
- Propagate correlation IDs across logs and traces.
- Emit stage-specific chat latency and failure metrics.
- Keep logs structured, secret-safe, and PII-minimized.
- Configure baseline alerts for reliability and safety regressions.

## Dependency Guidance

Use these skill sequences for common workflows:
- Contract/API changes: `CONTRACTS.skill.md` -> `BACKEND_API.skill.md` -> `FRONTEND_UI.skill.md` -> `TESTING_QA.skill.md` -> `PR_CHECKLIST.skill.md`.
- Safety/security changes: `SAFETY.skill.md` -> `SECURITY.skill.md` -> `AI_ORCHESTRATION.skill.md` -> `TESTING_QA.skill.md` -> `PR_CHECKLIST.skill.md`.
- Architecture/governance changes: `ARCHITECTURE.skill.md` -> `EVOLUTION.skill.md` -> `ADR_TEMPLATE.skill.md` + `README-decisions.skill.md` -> `PR_CHECKLIST.skill.md`.
- RAG changes: `RAG.skill.md` -> `CONTRACTS.skill.md` (citation object compatibility) -> `TESTING_QA.skill.md` -> `OBSERVABILITY.skill.md`.
