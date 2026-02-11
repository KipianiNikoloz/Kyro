# ADR Authoring Skill

1. **Skill Name**
- `adr-authoring-standard`

2. **Purpose**
Guide agents to produce complete, testable ADRs from the repository template so decisions include context, alternatives, migration/rollback strategy, and verification evidence.

3. **Scope**
In-scope items:
- Populate every section in `ADR_TEMPLATE.md`.
- Convert decision intent into explicit, testable statements.
- Capture alternatives, consequences, migration, and validation.

Out-of-scope items:
- Approving decisions organizationally.
- Replacing repository-wide evolution policy.

4. **Inputs & Preconditions**
Required inputs:
- `agents/templates/ADR_TEMPLATE.md`
- Impacted docs and proposed change rationale.
- Test and observability plan for validation section.

Assumptions:
- ADR filename already follows required naming policy.
- Decision owner role is known.

Constraints:
- Template structure must remain intact.
- Security and safety impacts must be reviewed when relevant.

5. **Definitions**
- `Decision`: Chosen approach expressed in explicit, testable terms.
- `Consequences`: Positive, tradeoff, and operational outcomes resulting from the decision.
- `Validation plan`: Required tests, telemetry checks, and documentation updates proving decision correctness.

6. **Principles & Policies (Normative)**
- MUST state purpose, scope, non-goals, key decisions, context, alternatives, consequences, and migration data. Source: `agents/templates/ADR_TEMPLATE.md#Purpose`
- MUST describe chosen approach in explicit, testable language. Source: `agents/templates/ADR_TEMPLATE.md#Decision`
- MUST document backward compatibility impact, migration steps, and rollback plan. Source: `agents/templates/ADR_TEMPLATE.md#Migration and compatibility`
- MUST include validation requirements (tests, observability, docs). Source: `agents/templates/ADR_TEMPLATE.md#Validation plan`
- MUST complete checklist items before finalizing ADR. Source: `agents/templates/ADR_TEMPLATE.md#Checklists`

Conflicts:
- No direct conflict identified; template does not define acceptance authority process, so external governance process must supply approver details.

7. **Standard Operating Procedure (SOP)**
1. Instantiate ADR from template and fill metadata fields (`Version`, `Status`, `Owner Role`, related docs).
2. Write context and problem statement with explicit constraints.
3. Specify decision in normative terms and enumerate alternatives with rejection rationale.
4. Document consequences, migration steps, compatibility impact, and rollback.
5. Define measurable validation plan and align with testing/observability docs.
6. Run checklist and stop if any section is placeholder text.

Fast path:
- Decision has low complexity but still requires ADR record.
- Keep alternatives concise but include all mandatory sections.

Full compliance path:
- Breaking or high-risk decision.
- Expand migration and validation with phased rollout and rollback triggers.

8. **Checklists**
Pre-flight checklist:
- [ ] Decision scope and affected systems identified.
- [ ] Related docs list complete.

Execution checklist:
- [ ] All template sections replaced with concrete content.
- [ ] Decision and migration sections are testable and explicit.

Review checklist:
- [ ] Security/safety impacts reviewed where applicable.
- [ ] Alternatives and tradeoffs are evidence-based.

Release/Completion checklist:
- [ ] ADR status updated to current lifecycle state.
- [ ] PR checklist and docs updates linked.

9. **Deliverables & Artifacts**
- New ADR file in `agents/decisions/` derived from template.
- Linked migration plan artifacts (if relevant): schema plan, contract diff, rollback notes.
- PR section `ADR Validation`: required tests/observability/doc updates.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "## Purpose|## Decision|## Migration and compatibility|## Validation plan" agents/templates/ADR_TEMPLATE.md`
- `rg -n "TODO|State|Reason" agents/decisions/ADR-*.md`
- `rg -n "Checklist" agents/decisions/ADR-*.md`

Pass criteria:
- No placeholder template text remains in authored ADR.
- Decision, migration, and validation sections are complete and measurable.

Fail criteria:
- ADR omits rollback or compatibility details for impactful changes.
- Checklist items left unresolved without justification.

11. **Failure Modes & Recovery**
- Failure mode: ADR only states intent, not testable decision criteria.
  Detection: decision section uses vague language without acceptance tests.
  Recovery: rewrite with MUST/SHOULD criteria and explicit validation methods.
- Failure mode: Migration plan missing for behavior-affecting decision.
  Detection: compatibility section empty or generic.
  Recovery: add phased migration, rollback triggers, and ownership.

12. **Security, Privacy, Compliance**
- Applicable requirements: auditable architecture governance and risk documentation.
- Enforcement in this skill: checklist requires security/safety review and related docs links.
- Never do:
  - Leave template placeholders in a committed ADR.
  - Mark ADR final without validation and migration content.

13. **Examples**
Happy path:
1. Team decides to enforce transactional apply idempotency.
2. ADR captures context, alternatives, consequences, and rollback if conflicts spike.
3. Validation plan lists contract tests, integration tests, and failure-rate metrics.

Edge case:
1. Decision appears low risk but changes safety response mode defaults.
2. Agent identifies safety boundary impact and expands migration + validation details.
3. ADR links safety, contracts, and QA updates before acceptance.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/templates/ADR_TEMPLATE.md`.
