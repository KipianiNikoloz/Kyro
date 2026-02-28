# Agents Operating Manual Skill

1. **Skill Name**
- `agents-operating-manual-execution`

2. **Purpose**
Enable an agent to use `/agents` as the authoritative operating system for Kyro MVP delivery, so architecture, contracts, security, testing, and governance remain synchronized for every non-trivial change.

3. **Scope**
In-scope items:
- Navigate `/agents` in the prescribed order.
- Identify impacted domains (`nutrition`, `fitness`, `health`, platform).
- Enforce source-of-truth split between architecture and contracts.
- Trigger required follow-on docs, tests, and ADR updates.

Out-of-scope items:
- Implementing product features directly.
- Replacing module-level code documentation.
- Enforcing a single vendor choice beyond documented constraints.

4. **Inputs & Preconditions**
Required inputs:
- `agents/README.md`
- `agents/MANIFEST.yaml`
- `agents/ROLES.md`
- Impacted domain docs under `agents/`

Assumptions:
- `agents/README.md` is current for the branch being changed.
- Required linked docs are present and readable.

Constraints:
- Preserve confirmation-before-mutation interaction pattern.
- Treat security and safety constraints as default-on requirements.

5. **Definitions**
- `Operating manual`: Canonical instructions governing design, delivery, and change control for the repository.
- `Source of truth`: Single document designated as canonical for a concern (architecture vs contract).
- `Confirmation-before-mutation`: User must explicitly approve mutations before apply.

6. **Principles & Policies (Normative)**
- MUST treat `agents/ARCHITECTURE.md` as canonical for topology and boundaries. Source: `agents/README.md#Key decisions`
- MUST treat `agents/CONTRACTS.md` as canonical for interface and behavior contracts. Source: `agents/README.md#Key decisions`
- MUST enforce typed action proposal plus explicit confirmation before mutation. Source: `agents/README.md#Key decisions`
- MUST update docs and ADRs when contracts or architecture change. Source: `agents/README.md#How to use this folder`
- SHOULD follow the prescribed read/use order before implementation. Source: `agents/README.md#How to use this folder`

Conflicts:
- No direct policy conflict identified in this source; dependency ordering ambiguity is handled via `agents/MANIFEST.yaml`.

7. **Standard Operating Procedure (SOP)**
1. Open `agents/MANIFEST.yaml` and list impacted docs by dependency chain.
2. Select primary and reviewer roles via `agents/ROLES.md`.
3. Read `agents/ARCHITECTURE.md` then impacted domain docs before proposing changes.
4. Validate required controls from security, safety, coding, and QA docs.
5. Produce change artifacts: updated docs, tests, checklist evidence, ADR if required.
6. Stop and escalate if architecture/contract changes are proposed without linked updates.

Fast path:
- Use when change is docs-only clarification with no behavior/contract effect.
- Require updated headers, cross-links, and checklist evidence only.

Full compliance path:
- Use for behavior, contract, schema, security, or orchestration changes.
- Require aligned updates across architecture/contracts/data/tests/security plus ADR when required.

8. **Checklists**
Pre-flight checklist:
- [ ] Impacted domain identified.
- [ ] Source-of-truth docs identified.

Execution checklist:
- [ ] Role owner and reviewers assigned.
- [ ] Dependent docs updated in same change.

Review checklist:
- [ ] Confirmation-before-mutation behavior preserved.
- [ ] Security/safety/testing links verified.

Release/Completion checklist:
- [ ] PR checklist completed.
- [ ] ADR added for architecture/contract boundary changes.

9. **Deliverables & Artifacts**
- `agents/skills/README.skill.md`: manual-use workflow and gates.
- `agents/skills/README.md`: index entry with when-to-use guidance.
- PR notes section `Agents Manual Compliance`: impacted docs, tests, ADR decision.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "ARCHITECTURE.md is the architecture source of truth|CONTRACTS.md is the interface" agents/README.md`
- `rg -n "How to use this folder|Checklists" agents/README.md`
- `rg -n "Agents Operating Manual Skill" agents/skills/README.skill.md`

Pass criteria:
- All mandatory policies above have source-cited rules.
- SOP includes stop conditions and fast/full paths.

Fail criteria:
- Missing source references for normative statements.
- Skill omits confirmation-before-mutation governance.

11. **Failure Modes & Recovery**
- Failure mode: Implements from a domain doc without checking canonical contract/architecture docs.
  Detection: PR changes behavior but no linked update in canonical docs.
  Recovery: Re-scope change, update canonical docs first, rerun checklist.
- Failure mode: Treats chat as plain text flow and bypasses action confirmation.
  Detection: No `requires_confirmation` evidence in design or tests.
  Recovery: Reintroduce typed-action + diff + apply flow and add contract/UI tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: default-on safety/security, transactional apply, auditability.
- Enforcement in this skill: requires linked review of `SECURITY.md`, `SAFETY.md`, and `TESTING_QA.md` before completion.
- Never do:
  - Skip security/safety checks because a change appears small.
  - Merge contract-impacting behavior without synchronized tests/docs.

13. **Examples**
Happy path:
1. Agent adds a new nutrition action type.
2. Agent updates contracts, backend validation, QA tests, and docs per manual order.
3. ADR/checklist evidence is included and merge is gated correctly.

Edge case:
1. Agent receives a request to change apply semantics quickly.
2. Dependency review reveals architecture and contract impact.
3. Agent halts fast path, triggers full compliance path, and requires ADR.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/README.md`.
