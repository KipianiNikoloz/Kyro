# Agents Manifest Governance Skill

1. **Skill Name**
- `agents-manifest-governance`

2. **Purpose**
Ensure `agents/MANIFEST.yaml` remains a reliable machine-readable control plane for document ownership, dependency mapping, versioning, and change governance across the `/agents` system.

3. **Scope**
In-scope items:
- Maintain manifest metadata (`docs_version`, `last_updated`, status).
- Keep document index, owners, and dependencies accurate.
- Keep role registry, domain registry, and tool registry synchronized.
- Enforce change-control requirements for contract/architecture updates.

Out-of-scope items:
- Defining runtime business logic.
- Replacing domain-specific contract details in source docs.

4. **Inputs & Preconditions**
Required inputs:
- `agents/MANIFEST.yaml`
- All referenced docs listed under `documents`.
- Proposed change set and impacted areas.

Assumptions:
- Path references in manifest are repo-relative.
- Role names in manifest align with `agents/ROLES.md`.

Constraints:
- Manifest must remain parseable YAML.
- Dependencies must be updated whenever source-of-truth docs change.

5. **Definitions**
- `Manifest`: Machine-readable index of docs, roles, dependencies, and governance metadata.
- `Dependency map`: Explicit `depends_on` relationships between instruction documents.
- `Change control`: Required update sequence and artifacts for governed changes.

6. **Principles & Policies (Normative)**
- MUST treat `ARCHITECTURE.md` as canonical for topology and boundaries. Source: `agents/MANIFEST.yaml#key_decisions`
- MUST treat `CONTRACTS.md` as canonical for interface contracts. Source: `agents/MANIFEST.yaml#key_decisions`
- MUST require docs and tests updates for behavior changes. Source: `agents/MANIFEST.yaml#key_decisions`
- MUST require ADRs for architectural and contract-level changes. Source: `agents/MANIFEST.yaml#key_decisions`
- MUST keep document paths valid and owner roles set per doc. Source: `agents/MANIFEST.yaml#checklists`
- SHOULD keep quality tooling and CI minimum checks aligned with repo practice. Source: `agents/MANIFEST.yaml#quality_tooling_recommendations`

Conflicts:
- No direct conflict in source; highest risk is drift between manifest dependencies and actual doc coupling.

7. **Standard Operating Procedure (SOP)**
1. Parse `agents/MANIFEST.yaml` and validate structure (`manifest_version`, docs metadata, owners, documents, checks).
2. For a proposed change, locate affected document IDs and traverse `depends_on` transitively.
3. Verify role ownership and reviewer expectations for each impacted doc.
4. Update `documents`, `depends_on`, `domains`, and `tool_registry` where applicable.
5. Evaluate whether `docs_version` bump is required (PATCH/MINOR/MAJOR via evolution rules).
6. Stop if any referenced path is missing or if contract changes lack ADR/test plan references.

Fast path:
- Use for metadata clarifications (owner/team/path correction).
- Update manifest and validate all referenced paths exist.

Full compliance path:
- Use when adding domains, tools, or changing document dependency graph.
- Update manifest + impacted docs + ADR/checklist evidence in one atomic change.

8. **Checklists**
Pre-flight checklist:
- [ ] Target change mapped to manifest document IDs.
- [ ] Existing dependencies reviewed.

Execution checklist:
- [ ] Paths, owners, and `depends_on` updated consistently.
- [ ] `docs_version` and `last_updated` evaluated and updated.

Review checklist:
- [ ] All manifest paths resolve.
- [ ] Role registry and document owners are coherent.

Release/Completion checklist:
- [ ] Required contract-change controls captured.
- [ ] Manifest checklists and examples still reflect current architecture.

9. **Deliverables & Artifacts**
- `agents/MANIFEST.yaml`: updated authoritative index.
- Change note `manifest-impact-summary.md` (or PR section): affected IDs, dependencies touched, version bump rationale.
- Updated `agents/skills/skill-map.yml` mapping tags/aliases after manifest-level changes.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "docs_version|documents:|depends_on|change_control" agents/MANIFEST.yaml`
- `Get-Content agents/MANIFEST.yaml | ConvertFrom-Yaml | Out-Null`
- `rg -n "agents/MANIFEST.yaml" agents/skills/MANIFEST.skill.md`

Pass criteria:
- YAML parses successfully and all referenced files exist.
- Every changed document entry includes owner and purpose.

Fail criteria:
- Broken YAML or stale path references.
- Contract/architecture affecting changes without change-control entries.

11. **Failure Modes & Recovery**
- Failure mode: Adds or renames docs without updating manifest dependencies.
  Detection: PR introduces doc changes but manifest graph unchanged.
  Recovery: Recompute `depends_on` links and revalidate full graph.
- Failure mode: `docs_version` not bumped for meaningful scope changes.
  Detection: MINOR/MAJOR requirement appears in diff without version bump.
  Recovery: Apply correct semantic bump and document rationale.

12. **Security, Privacy, Compliance**
- Applicable requirements: governance auditability, change control, ADR traceability.
- Enforcement in this skill: requires explicit link between manifest updates and governed change artifacts.
- Never do:
  - Commit manifest updates that reference non-existent paths.
  - Remove required contract-change controls from manifest policy blocks.

13. **Examples**
Happy path:
1. Team adds a new `mobility` domain with tools.
2. Agent updates `domains`, `tool_registry`, and dependent docs list.
3. Manifest passes YAML/path checks and links to required ADR/docs updates.

Edge case:
1. Contract file moves path during refactor.
2. Agent detects stale manifest path and blocked dependency references.
3. Agent updates `documents` entries and validates path graph before completion.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/MANIFEST.yaml`.
