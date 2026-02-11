# Agents Documentation Evolution Skill

1. **Skill Name**
- `agents-doc-evolution`

2. **Purpose**
Control safe evolution of `/agents` so documentation stays synchronized with behavior, contracts, and boundaries through versioning rules, dependency-aware updates, and ADR governance.

3. **Scope**
In-scope items:
- Apply docs versioning policy (PATCH/MINOR/MAJOR).
- Execute dependency-driven doc update workflow.
- Trigger and manage ADR creation requirements.
- Keep manifest and cross-links coherent during updates.

Out-of-scope items:
- Heavy governance for trivial copy edits.
- Replacing implementation-level release management.

4. **Inputs & Preconditions**
Required inputs:
- `agents/EVOLUTION.md`
- `agents/MANIFEST.yaml`
- `agents/templates/ADR_TEMPLATE.md`
- `agents/templates/PR_CHECKLIST.md`

Assumptions:
- All impacted docs are listed in `MANIFEST.yaml`.
- Proposed change has a clear behavior/contract impact statement.

Constraints:
- Architecture/contract/security boundary changes require ADR.
- Related docs must be updated atomically with behavioral changes.

5. **Definitions**
- `docs_version`: Folder-level semantic version in `MANIFEST.yaml`.
- `Per-file header fields`: `Version`, `Last Updated`, `Owner Role` metadata in docs.
- `ADR-required change`: Breaking API contract, safety boundary, breaking schema, or major architecture shift.

6. **Principles & Policies (Normative)**
- MUST keep `/agents` updated alongside behavior and contract changes. Source: `agents/EVOLUTION.md#Key decisions`
- MUST create ADRs for architecture/contract/security boundary changes. Source: `agents/EVOLUTION.md#Key decisions`
- MUST keep `MANIFEST.yaml` current as the index of record. Source: `agents/EVOLUTION.md#Key decisions`
- MUST follow semantic bump policy (PATCH/MINOR/MAJOR). Source: `agents/EVOLUTION.md#Versioning scheme`
- MUST identify impacted docs via manifest dependencies before editing. Source: `agents/EVOLUTION.md#Update workflow`

Conflicts:
- No direct conflict; ambiguity exists on exact bump threshold for some additive changes, so rationale must be documented explicitly.

7. **Standard Operating Procedure (SOP)**
1. Read manifest dependencies and compute impacted doc set.
2. Classify change type (clarification, additive requirement, breaking shift).
3. Decide ADR requirement using documented triggers.
4. Update all impacted docs in one change; do not split dependent updates.
5. Update per-file headers and `docs_version` with rationale.
6. Run PR checklist and link ADR if required; stop if any dependency remains stale.

Fast path:
- Clarification-only change with no behavior/contract impact.
- Update affected doc header fields and cross-links, no ADR.

Full compliance path:
- Behavior/contract/security/architecture change.
- Update full dependency set, create ADR, run complete checklist.

8. **Checklists**
Pre-flight checklist:
- [ ] Impacted docs identified via manifest dependencies.
- [ ] ADR requirement decision recorded.

Execution checklist:
- [ ] All impacted docs updated together.
- [ ] Header metadata and `docs_version` updated appropriately.

Review checklist:
- [ ] Cross-links validate against current file paths.
- [ ] ADR includes migration and rollback when required.

Release/Completion checklist:
- [ ] PR checklist completed.
- [ ] Evolution workflow evidence included in PR notes.

9. **Deliverables & Artifacts**
- Updated governed docs under `agents/`.
- `agents/decisions/ADR-YYYYMMDD-*.md` when required.
- PR section `Agents Evolution`: impact set, version bump rationale, ADR link.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Versioning scheme|Update workflow|ADR required" agents/EVOLUTION.md`
- `rg -n "docs_version|depends_on" agents/MANIFEST.yaml`
- `rg -n "agents-doc-evolution" agents/skills/EVOLUTION.skill.md`

Pass criteria:
- Version bump rationale is explicit and matches policy.
- Every impacted dependency doc is updated or explicitly unchanged with reason.

Fail criteria:
- Stale manifest links or missing header updates.
- ADR-required change merged without ADR artifact.

11. **Failure Modes & Recovery**
- Failure mode: Change updates one doc but omits dependent docs.
  Detection: manifest dependency chain includes untouched files with stale statements.
  Recovery: update full impacted set and rerun checklist.
- Failure mode: Misclassified semantic version bump.
  Detection: review finds behavior change under PATCH.
  Recovery: adjust `docs_version`, document classification rationale.

12. **Security, Privacy, Compliance**
- Applicable requirements: governed change process, auditable architecture/contract shifts.
- Enforcement in this skill: mandatory ADR trigger checks and manifest synchronization.
- Never do:
  - Merge boundary changes without ADR.
  - Leave `MANIFEST.yaml` stale after doc restructuring.

13. **Examples**
Happy path:
1. Team adds RAG reranking as additive behavior.
2. Agent updates RAG, contracts, testing docs; records MINOR bump.
3. PR checklist passes with ADR if policy deems required.

Edge case:
1. Emergency contract patch appears non-breaking initially.
2. Dependency scan shows frontend response shape impact.
3. Agent upgrades process to full path, creates ADR, updates version accordingly.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/EVOLUTION.md`.
