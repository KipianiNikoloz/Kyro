# Role Ownership and Handoff Skill

1. **Skill Name**
- `role-ownership-handoffs`

2. **Purpose**
Operationalize role-based ownership and review handoffs so multi-area changes ship predictably with explicit accountability, cross-functional review, and synchronized docs/tests.

3. **Scope**
In-scope items:
- Assign primary role owner per change.
- Determine required reviewer roles from impacted areas.
- Enforce handoff protocol and role-specific guardrails.
- Ensure contract changes include backend/frontend/QA/doc sync.

Out-of-scope items:
- HR org design.
- Repository permission administration.

4. **Inputs & Preconditions**
Required inputs:
- `agents/ROLES.md`
- `agents/MANIFEST.yaml`
- Change impact summary (areas, contracts, risks).

Assumptions:
- Role names are used consistently across docs and PR workflow.
- A single primary owner can be identified for each change.

Constraints:
- Multi-area changes require reviewer roles from each impacted domain.
- Security/safety-sensitive changes require `safety_security_agent` review.

5. **Definitions**
- `Primary role owner`: Single accountable role for delivery and risk declaration.
- `Reviewer role`: Impacted role that must validate change against its checklist.
- `Handoff protocol`: Ordered coordination steps from owner declaration through docs signoff.

6. **Principles & Policies (Normative)**
- MUST declare a primary role owner for every change. Source: `agents/ROLES.md#Key decisions`
- SHOULD include reviewer roles for all impacted areas in multi-area changes. Source: `agents/ROLES.md#Key decisions`
- MUST include docs and tests updates for contract changes. Source: `agents/ROLES.md#Key decisions`
- MUST NOT bypass user scoping, unsafe coaching boundaries, or explicit confirmation flow in role execution. Source: `agents/ROLES.md#Role matrix`
- MUST complete the documented handoff protocol before completion. Source: `agents/ROLES.md#Handoff protocol`

Conflicts:
- No direct conflict; residual ambiguity exists when two roles have equal blast radius. Resolve by selecting one primary owner and listing co-owner reviewer.

7. **Standard Operating Procedure (SOP)**
1. Classify change impact by module/domain (backend, frontend, orchestration, RAG, safety, QA, docs).
2. Assign one primary owner role and record risk summary.
3. Attach all impacted reviewer roles and required checklist domains.
4. Execute handoff sequence: owner statement -> reviewer validations -> QA confirmation -> docs coherence check.
5. Collect objective evidence (tests, checklist, doc links, ADR where applicable).
6. Stop if contract/security/safety changes proceed without required role reviews.

Fast path:
- Single-domain non-contract change with one owner and one reviewer.
- Requires role declaration, basic QA evidence, and docs coherence check.

Full compliance path:
- Multi-domain or contract/security/safety change.
- Requires full matrix review, QA signoff, and documentation maintainer confirmation.

8. **Checklists**
Pre-flight checklist:
- [ ] Primary owner role chosen.
- [ ] Impacted domains and role matrix mapped.

Execution checklist:
- [ ] Handoff protocol executed in order.
- [ ] Contract changes reviewed by backend + frontend + QA.

Review checklist:
- [ ] Safety/security review included when applicable.
- [ ] Architecture shifts include ADR and platform review.

Release/Completion checklist:
- [ ] Documentation maintainer confirms coherence.
- [ ] Evidence of role-specific checks attached to PR.

9. **Deliverables & Artifacts**
- PR section `Role Ownership`: primary owner, reviewers, risks.
- `role-review-evidence.md` (or equivalent PR note): checklist outcomes by role.
- Linked test/doc/ADR artifacts proving role responsibilities were met.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Every change MUST have a primary role owner|Handoff protocol" agents/ROLES.md`
- `rg -n "Role matrix|Must not do" agents/ROLES.md`
- `rg -n "role-ownership-handoffs" agents/skills/ROLES.skill.md`

Pass criteria:
- Primary owner and impacted reviewers are explicitly documented.
- Required role review for contracts/security/safety is present.

Fail criteria:
- Missing owner role or skipped mandatory reviewer role.
- No QA or docs signoff evidence for governed changes.

11. **Failure Modes & Recovery**
- Failure mode: Role ownership is implicit or missing.
  Detection: PR lacks owner declaration or matrix mapping.
  Recovery: Pause merge, assign owner, rerun handoff protocol.
- Failure mode: Contract change reviewed by only one implementation role.
  Detection: Backend/frontend/QA/doc checks not all present.
  Recovery: Add missing reviewers and complete pending validations.

12. **Security, Privacy, Compliance**
- Applicable requirements: explicit accountability, review segregation, safety/security gates.
- Enforcement in this skill: mandatory reviewer roles for sensitive change categories.
- Never do:
  - Merge with undefined owner responsibility.
  - Treat safety/security changes as optional reviews.

13. **Examples**
Happy path:
1. New fitness action affects orchestration, backend schema, frontend diff view.
2. Primary owner is `ai_orchestration_agent`; reviewers include backend, frontend, QA, docs.
3. Handoff evidence and tests are attached; docs and ADR updated.

Edge case:
1. Urgent bugfix touches both security and chat flow.
2. Team proposes skipping safety/security review.
3. Skill blocks completion until safety_security and QA reviews are complete.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/ROLES.md`.
