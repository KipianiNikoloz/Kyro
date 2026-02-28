# MVP Architecture Governance Skill

1. **Skill Name**
- `mvp-architecture-governance`

2. **Purpose**
Translate the architecture source of truth into executable engineering guardrails so topology, boundaries, and interaction patterns remain stable while the MVP evolves.

3. **Scope**
In-scope items:
- Enforce modular-monolith boundaries and responsibilities.
- Preserve chat typed-action -> diff preview -> confirmed apply pattern.
- Maintain domain tool split between orchestration and deterministic logic.
- Align storage, RAG, safety, and observability architecture expectations.

Out-of-scope items:
- Full microservice decomposition for MVP.
- Multi-region deployment architecture.

4. **Inputs & Preconditions**
Required inputs:
- `agents/ARCHITECTURE.md`
- `agents/CONTRACTS.md`
- `agents/DATA_MODEL.md`
- Proposed architectural or implementation change summary.

Assumptions:
- FastAPI modular monolith remains the current deployment model.
- Frontend is Next.js with authenticated domain routes.

Constraints:
- Mutation must remain confirmation-gated and transactional.
- Deterministic numeric logic must stay in tools, not prompts.

5. **Definitions**
- `Modular monolith`: Single deployable service with strict internal module boundaries.
- `Plan diff preview`: Backend-computed deterministic delta shown before apply.
- `Curated-only RAG`: Retrieval limited to repository-curated markdown sources.

6. **Principles & Policies (Normative)**
- MUST keep backend as FastAPI modular monolith with clear module boundaries. Source: `agents/ARCHITECTURE.md#Key decisions`
- MUST preserve typed actions with explicit confirmation before plan mutation. Source: `agents/ARCHITECTURE.md#Core interaction pattern (non-negotiable)`
- MUST have backend compute diff previews for mutable proposals. Source: `agents/ARCHITECTURE.md#Core interaction pattern (non-negotiable)`
- MUST keep deterministic/numeric domain logic in tools, not prompts/orchestrator. Source: `agents/ARCHITECTURE.md#Domain agents + tools (LangChain)`
- MUST keep RAG sources curated-only in MVP. Source: `agents/ARCHITECTURE.md#RAG template (curated docs only)`
- SHOULD include citations for non-trivial guidance when relevant chunks exist. Source: `agents/ARCHITECTURE.md#Citation policy`

Conflicts:
- No direct conflict in source; ambiguity exists on optional router strategy (deterministic route vs optional router) and should be resolved per domain reliability needs.

7. **Standard Operating Procedure (SOP)**
1. Classify proposed change by architecture layer (frontend, backend module, orchestration, tooling, data, safety, RAG).
2. Verify boundary ownership using architecture module map and layer table.
3. Validate interaction invariants: typed actions, diff preview, explicit apply confirmation.
4. Confirm supporting contract/data/security/testing docs are updated together.
5. If architecture boundary shift is material, create ADR and migration path.
6. Stop if change introduces hidden mutation path or shifts deterministic logic into prompts.

Fast path:
- Internal refactor preserving boundaries and contracts.
- Validate invariants and update affected docs/tests only.

Full compliance path:
- Boundary or contract-affecting architecture change.
- Update architecture + contracts + data + tests + ADR in one governed change.

8. **Checklists**
Pre-flight checklist:
- [ ] Affected architecture layers identified.
- [ ] Invariant impact assessed (`confirmation`, `diff`, `transactional apply`).

Execution checklist:
- [ ] Module boundaries and ownership preserved.
- [ ] Related contracts/data/safety docs updated.

Review checklist:
- [ ] Deterministic tool logic remains outside prompts.
- [ ] Curated-only RAG and safety hooks preserved.

Release/Completion checklist:
- [ ] Architecture checklists in source doc satisfied.
- [ ] ADR created for significant boundary shifts.

9. **Deliverables & Artifacts**
- Updated architecture statements in `agents/ARCHITECTURE.md` when boundaries change.
- Supporting updates in `agents/CONTRACTS.md`, `agents/DATA_MODEL.md`, and relevant implementation docs.
- ADR artifact for major shifts: `agents/decisions/ADR-YYYYMMDD-*.md`.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "non-negotiable|requires_confirmation|plan_diff" agents/ARCHITECTURE.md`
- `rg -n "Deterministic numeric/program logic MUST live in tools" agents/ARCHITECTURE.md`
- `rg -n "mvp-architecture-governance" agents/skills/ARCHITECTURE.skill.md`

Pass criteria:
- Core interaction pattern invariants are unchanged or intentionally governed via ADR.
- Boundary ownership remains explicit and testable.

Fail criteria:
- New mutation path bypasses apply endpoint confirmation.
- Architecture change lands without dependent contract/data/test updates.

11. **Failure Modes & Recovery**
- Failure mode: Orchestrator directly mutates plan state.
  Detection: implementation path bypasses `/actions/{domain}/apply`.
  Recovery: move mutation to actions module and restore transactional apply path.
- Failure mode: Prompt contains source-of-truth math.
  Detection: formulas encoded in prompts instead of tool logic.
  Recovery: migrate calculations to deterministic tools and add regression tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: safety-first wellness boundaries, transaction integrity, auditable apply flow.
- Enforcement in this skill: requires safety/security/testing doc synchronization for architecture-affecting changes.
- Never do:
  - Introduce direct DB mutation from agent/orchestrator layers.
  - Allow unconfirmed plan mutations in UI/backend flow.

13. **Examples**
Happy path:
1. Team adds a new fitness adjustment tool.
2. Agent keeps logic in tool, schema in contracts, and apply path transactional.
3. Frontend still renders diff preview and requires explicit confirmation.

Edge case:
1. Proposed optimization suggests applying actions during stream completion.
2. Skill flags violation of non-negotiable interaction pattern.
3. Team redesigns to keep preview-first and apply-on-confirmation behavior.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/ARCHITECTURE.md`.
