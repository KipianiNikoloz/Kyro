# ADR Log Management Skill

1. **Skill Name**
- `adr-log-management`

2. **Purpose**
Standardize creation, naming, lifecycle management, and traceability of ADR records so architectural and contract decisions remain discoverable and auditable over time.

3. **Scope**
In-scope items:
- ADR storage location and naming conventions.
- ADR status lifecycle handling.
- Required links to impacted docs and migration notes.

Out-of-scope items:
- Recording every minor implementation detail.
- Replacing the ADR template content requirements.

4. **Inputs & Preconditions**
Required inputs:
- `agents/decisions/README.md`
- `agents/templates/ADR_TEMPLATE.md`
- Impacted architecture/contract/security docs.

Assumptions:
- ADR files are Markdown and stored in-repo.
- Decision approver process exists outside this skill.

Constraints:
- Filename format is mandatory.
- Superseded ADRs must link replacements.

5. **Definitions**
- `ADR`: Architecture Decision Record documenting rationale and consequences.
- `Superseded`: ADR status indicating replacement by a newer accepted ADR.
- `Impacted docs`: contracts/architecture/policy docs touched by the decision.

6. **Principles & Policies (Normative)**
- MUST store ADRs under `agents/decisions/`. Source: `agents/decisions/README.md#Key decisions`
- MUST name ADR files as `ADR-YYYYMMDD-short-title.md`. Source: `agents/decisions/README.md#Key decisions`
- MUST include links to impacted docs and migration notes. Source: `agents/decisions/README.md#Key decisions`
- MUST set and maintain status lifecycle (`Proposed`, `Accepted`, superseded/rejected). Source: `agents/decisions/README.md#Process`

Conflicts:
- No direct conflict identified; date format and timezone for `YYYYMMDD` is not explicitly defined.

7. **Standard Operating Procedure (SOP)**
1. Copy `agents/templates/ADR_TEMPLATE.md` to a new ADR filename using required pattern.
2. Populate purpose, scope, decision, alternatives, consequences, and migration sections.
3. Set `Status` to `Proposed` initially; update to `Accepted` after approval.
4. Link all impacted docs and include compatibility/rollback notes.
5. If replacing prior decision, update old ADR status to superseded and add forward link.
6. Stop if filename/status/link requirements are incomplete.

Fast path:
- Non-breaking but notable architecture clarification.
- Create ADR with concise context and explicit no-migration note.

Full compliance path:
- Breaking contract/safety/architecture change.
- Complete full template, migration plan, rollback plan, and supersession updates.

8. **Checklists**
Pre-flight checklist:
- [ ] ADR requirement confirmed.
- [ ] Impacted docs list prepared.

Execution checklist:
- [ ] Filename uses required pattern.
- [ ] Status and owner fields are populated.

Review checklist:
- [ ] Migration and compatibility sections are complete.
- [ ] Related docs links are valid.

Release/Completion checklist:
- [ ] Superseded ADR links updated if applicable.
- [ ] PR references ADR path.

9. **Deliverables & Artifacts**
- `agents/decisions/ADR-YYYYMMDD-short-title.md`: completed ADR.
- Update to superseded ADR files when applicable.
- PR section `ADR Evidence`: status, rationale summary, impacted docs.

10. **Quality Gates & Verification**
Verification steps:
- `Get-ChildItem agents/decisions -Filter "ADR-*.md" | Select-Object Name`
- `rg -n "Status:|Migration and compatibility|Related Docs" agents/decisions/ADR-*.md`
- `rg -n "ADR filename format MUST" agents/decisions/README.md`

Pass criteria:
- ADR filename pattern and status lifecycle are compliant.
- Impact and migration links are present and resolvable.

Fail criteria:
- Missing migration notes for breaking changes.
- ADR lacks links to impacted contracts/docs.

11. **Failure Modes & Recovery**
- Failure mode: ADR created with inconsistent naming.
  Detection: file does not match `ADR-YYYYMMDD-short-title.md`.
  Recovery: rename file and update all references.
- Failure mode: superseded relationship not maintained.
  Detection: conflicting ADRs exist without cross-links.
  Recovery: update old ADR status and add replacement linkage.

12. **Security, Privacy, Compliance**
- Applicable requirements: auditable governance trail and controlled change records.
- Enforcement in this skill: mandatory impacted-doc and migration linkage.
- Never do:
  - Store ADRs outside `agents/decisions/`.
  - Approve breaking shifts without migration/rollback documentation.

13. **Examples**
Happy path:
1. Team introduces mandatory idempotency key for apply endpoint.
2. Agent creates `ADR-20260211-apply-idempotency.md` from template.
3. ADR is accepted and linked from contracts, backend, and security docs.

Edge case:
1. New ADR replaces prior routing strategy.
2. Agent marks old ADR superseded and links replacement.
3. Both files remain searchable and lifecycle-consistent.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/decisions/README.md`.
