# PR Merge Gate Compliance Skill

1. **Skill Name**
- `pr-merge-gate-compliance`

2. **Purpose**
Apply the repository's unified PR gate so merges demonstrate compliance with architecture, contracts, security, testing, safety, UI/UX, observability, and documentation requirements.

3. **Scope**
In-scope items:
- Execute all sections of `PR_CHECKLIST.md` for relevant change types.
- Validate confirmation/diff/apply workflow integrity.
- Enforce docs, tests, and manifest coherence for contract changes.

Out-of-scope items:
- Replacing reviewer judgment.
- Defining new policy beyond existing checklist and linked docs.

4. **Inputs & Preconditions**
Required inputs:
- `agents/templates/PR_CHECKLIST.md`
- PR diff and impacted domains.
- Test, lint, typecheck, and observability evidence.

Assumptions:
- PR description can be edited to include checklist evidence.
- Impacted doc set is known via manifest/dependency review.

Constraints:
- Contract-impacting changes require docs + tests + ADR (if breaking).
- Mutation path must preserve confirmation-before-apply and transactional integrity.

5. **Definitions**
- `Core checklist`: Baseline merge criteria for scope, docs, manifest, and version headers.
- `Contract-impacting change`: Update that alters request/response/events/action schemas or apply behavior.
- `Merge gate`: Set of objective checks that must pass before merge.

6. **Principles & Policies (Normative)**
- MUST pass mandatory checks before merge. Source: `agents/templates/PR_CHECKLIST.md#Key decisions`
- MUST update docs and tests for contract-impacting changes. Source: `agents/templates/PR_CHECKLIST.md#Key decisions`
- MUST preserve confirmation -> diff preview -> apply flow. Source: `agents/templates/PR_CHECKLIST.md#Architecture/contracts`
- MUST enforce authorization/user scoping and transactional idempotent apply on backend changes. Source: `agents/templates/PR_CHECKLIST.md#Backend/API`
- MUST ensure curated-only RAG and validated safety mode behavior. Source: `agents/templates/PR_CHECKLIST.md#AI/RAG/safety`
- MUST run lint, typecheck, and tests. Source: `agents/templates/PR_CHECKLIST.md#Testing/CI`

Conflicts:
- No direct conflict; ambiguity exists on strictness for docs-only PRs, so only relevant sections may be marked N/A with rationale.

7. **Standard Operating Procedure (SOP)**
1. Classify PR impact across checklist sections (core, architecture, backend, frontend, AI/RAG/safety, security, testing, observability).
2. Populate checklist items with evidence links (files, tests, logs, screenshots if UI).
3. Validate contract-related updates in docs, tests, and ADR when breaking.
4. Validate backend/ frontend/ orchestration invariants for mutation flow.
5. Confirm CI minimum checks pass.
6. Stop merge when any mandatory item is unchecked or unsupported.

Fast path:
- Docs-only or narrow internal refactor with no behavior change.
- Complete core section and mark non-applicable sections with reason.

Full compliance path:
- Behavior/contract/security/orchestration/UI-affecting PR.
- Complete all relevant sections and attach objective evidence for each.

8. **Checklists**
Pre-flight checklist:
- [ ] PR impact categories identified.
- [ ] Required reviewers and docs selected.

Execution checklist:
- [ ] Checklist items completed with evidence.
- [ ] Contract/security/testing updates completed where required.

Review checklist:
- [ ] No unchecked mandatory gate remains.
- [ ] N/A items include explicit rationale.

Release/Completion checklist:
- [ ] CI checks pass (`lint`, `typecheck`, `tests`).
- [ ] Final PR notes include checklist summary.

9. **Deliverables & Artifacts**
- Completed checklist in PR description aligned to `agents/templates/PR_CHECKLIST.md`.
- Linked artifacts: doc diffs, test output, ADR links, observability updates.
- Optional `pr-gate-report.md` summarizing pass/fail by section.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "### Core|### Architecture/contracts|### Testing/CI" agents/templates/PR_CHECKLIST.md`
- `rg -n "lint|typecheck|tests pass" agents/templates/PR_CHECKLIST.md`
- `rg -n "pr-merge-gate-compliance" agents/skills/PR_CHECKLIST.skill.md`

Pass criteria:
- Every relevant checklist line has evidence or justified N/A.
- No merge proceeds with failing CI minimum gates.

Fail criteria:
- Missing contract/docs/test synchronization for impacted changes.
- Security/safety-critical sections skipped without rationale.

11. **Failure Modes & Recovery**
- Failure mode: Checklist completed as a formality without evidence.
  Detection: checked boxes with no linked artifacts.
  Recovery: require objective evidence per section before approval.
- Failure mode: PR merges with mutation-flow regression.
  Detection: no explicit validation of confirmation/diff/apply.
  Recovery: block merge, add tests and UX/backend evidence, rerun gate.

12. **Security, Privacy, Compliance**
- Applicable requirements: secure auth/scoping, no secret logging, SSE isolation, safety enforcement.
- Enforcement in this skill: sections require explicit security and safety validation evidence.
- Never do:
  - Mark security items complete without validation artifacts.
  - Ignore observability requirements for new failure modes.

13. **Examples**
Happy path:
1. PR adds new health action schema.
2. Checklist captures contracts, backend validation, frontend preview, QA, safety, and observability updates.
3. CI passes and merge gate is satisfied.

Edge case:
1. Urgent bugfix claims no contract impact.
2. Review finds SSE payload field rename.
3. Skill upgrades PR to full contract-impacting gate with docs/tests updates.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/templates/PR_CHECKLIST.md`.

