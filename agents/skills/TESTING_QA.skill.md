# Testing and QA Gatekeeping Skill

1. **Skill Name**
- `testing-qa-gatekeeping`

2. **Purpose**
Operationalize mandatory testing and regression controls so deterministic logic, contracts, orchestration behavior, and UI safety remain stable across changes.

3. **Scope**
In-scope items:
- Unit, integration, contract, frontend, and optional E2E coverage expectations.
- Mandatory domain test obligations.
- Golden conversation regression framework.
- Definition-of-done checklists by change type.

Out-of-scope items:
- Chasing arbitrary 100% coverage without signal.
- Replacing engineering judgment on risk prioritization.

4. **Inputs & Preconditions**
Required inputs:
- `agents/TESTING_QA.md`
- Changed contracts/code paths and risk assessment.
- Existing test suites and CI workflow.

Assumptions:
- Test harness supports domain fixtures and golden conversations.
- Contract tests can validate SSE event shape and ordering.

Constraints:
- Bug fixes must include regression tests.
- Orchestration changes require golden conversation updates.

5. **Definitions**
- `Golden conversation`: Fixture-driven expectation test validating orchestration behavior end-to-end.
- `Contract test`: Test asserting API/SSE schema shape, ordering, and error behavior.
- `DoD checklist`: Required test classes for a given change category.

6. **Principles & Policies (Normative)**
- MUST provide strong unit coverage for core deterministic logic. Source: `agents/TESTING_QA.md#Key decisions`
- MUST include contract tests for API/SSE/action envelope behavior. Source: `agents/TESTING_QA.md#Key decisions`
- MUST add regression tests for every bug fix. Source: `agents/TESTING_QA.md#Key decisions`
- MUST update golden conversations for orchestration changes. Source: `agents/TESTING_QA.md#Key decisions`
- MUST test mandatory areas: nutrition targets, fitness progression, action schema validation, safety gating. Source: `agents/TESTING_QA.md#Mandatory tests`
- MUST run CI minimum checks: lint, typecheck, tests. Source: `agents/TESTING_QA.md#CI expectations`

Conflicts:
- No direct conflict; ambiguity exists on minimal acceptable golden coverage breadth per domain.

7. **Standard Operating Procedure (SOP)**
1. Map change to required test matrix layers (tools, integration, contracts, orchestration, frontend).
2. Add/adjust failing tests first for bug fixes or behavior changes.
3. Update mandatory domain tests and golden conversation fixtures where impacted.
4. Run full relevant suite, including contract shape/order and rollback/idempotency paths.
5. Document residual risk and any scoped test deferrals.
6. Stop if required test categories are missing for impacted areas.

Fast path:
- Non-behavioral refactor with unchanged contracts.
- Run targeted unit/integration checks plus smoke contract validation.

Full compliance path:
- Contract/orchestration/safety/UI behavior changes.
- Execute full matrix and golden regressions with evidence.

8. **Checklists**
Pre-flight checklist:
- [ ] Impacted layers mapped to required matrix.
- [ ] Mandatory test obligations identified.

Execution checklist:
- [ ] New/updated tests cover changed behavior and edge cases.
- [ ] Golden fixtures updated where orchestration changed.

Review checklist:
- [ ] Contract tests validate SSE shape/order and errors.
- [ ] Safety mode gating tests cover all required modes.

Release/Completion checklist:
- [ ] CI minimum checks pass.
- [ ] Regression evidence included in PR notes.

9. **Deliverables & Artifacts**
- Updated tests by layer (unit/integration/contract/frontend/golden).
- Test execution report with pass/fail and coverage of required matrix items.
- Regression note linking bug IDs to reproducer and fix validation.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Required test matrix|Mandatory tests|Golden conversation" agents/TESTING_QA.md`
- `rg -n "Definition of Done checklists|CI expectations" agents/TESTING_QA.md`
- `rg -n "testing-qa-gatekeeping" agents/skills/TESTING_QA.skill.md`

Pass criteria:
- All impacted mandatory test categories have passing evidence.
- Golden conversations remain stable or intentionally updated with rationale.

Fail criteria:
- Behavior change shipped without corresponding regression or contract test.
- Safety/mutation gating paths untested.

11. **Failure Modes & Recovery**
- Failure mode: tests cover happy path only.
  Detection: missing negative/edge-case assertions for validation and safety modes.
  Recovery: add edge, invalid-input, and rollback tests.
- Failure mode: orchestration update without golden fixture revision.
  Detection: fixture expectations stale or absent for changed action behavior.
  Recovery: update domain fixtures and rerun regression suite.

12. **Security, Privacy, Compliance**
- Applicable requirements: safety gating, auth scoping, transactional mutation guarantees.
- Enforcement in this skill: mandatory test categories include security/safety-critical behaviors.
- Never do:
  - Waive mandatory tests without explicit risk acceptance.
  - Treat failing golden regressions as non-blocking for orchestration changes.

13. **Examples**
Happy path:
1. Fitness progression rule update changes set progression math.
2. Agent updates unit tests, contract tests, and impacted golden conversations.
3. CI checks pass and regression matrix evidence is attached.

Edge case:
1. Bugfix only touches error text but changes error code.
2. Contract tests catch mismatch and block merge.
3. Agent updates spec/tests or reverts code to preserve contract.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/TESTING_QA.md`.
