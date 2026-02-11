# Skill Template

Use this template for new `agents/skills/*.skill.md` files.

1. **Skill Name**
- `<short-precise-skill-name>`

2. **Purpose**
`<one paragraph explaining what this skill enables and why it exists>`

3. **Scope**
In-scope items:
- `<item>`
- `<item>`

Out-of-scope items:
- `<item>`
- `<item>`

4. **Inputs & Preconditions**
Required inputs:
- `<source instruction files>`
- `<affected code/config/docs>`
- `<approvals or environment preconditions>`

Assumptions:
- `<assumption>`
- `<assumption>`

Constraints:
- `<security/compliance/branching/runtime constraints>`
- `<delivery constraints>`

5. **Definitions**
- `<term>`: `<definition or "Not defined">`
- `<term>`: `<definition or "Not defined">`
- `<term>`: `<definition or "Not defined">`

6. **Principles & Policies (Normative)**
- MUST `<normative requirement>`. Source: `agents/<path>#<heading>`
- SHOULD `<normative recommendation>`. Source: `agents/<path>#<heading>`
- MUST NOT `<prohibited behavior>`. Source: `agents/<path>#<heading>`

Conflicts:
- `<conflict description and references>`
- `None identified.`

7. **Standard Operating Procedure (SOP)**
1. `<step>`
2. `<step with decision point>`
3. `<step with evidence artifact requirement>`
4. `<stop condition>`

Fast path:
- `<conditions for fast path>`
- `<minimum required outputs>`

Full compliance path:
- `<full workflow details>`
- `<extra review/governance gates>`

8. **Checklists**
Pre-flight checklist:
- [ ] `<check>`
- [ ] `<check>`

Execution checklist:
- [ ] `<check>`
- [ ] `<check>`

Review checklist:
- [ ] `<check>`
- [ ] `<check>`

Release/Completion checklist:
- [ ] `<check>`
- [ ] `<check>`

9. **Deliverables & Artifacts**
- `<artifact path>`: `<minimal content outline>`
- `<artifact path>`: `<minimal content outline>`

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "<required token or section>" agents/<file>`
- `<test/lint/contract command>`

Pass criteria:
- `<objective pass rule>`
- `<objective pass rule>`

Fail criteria:
- `<objective fail rule>`
- `<objective fail rule>`

11. **Failure Modes & Recovery**
- Failure mode: `<mode>`
  Detection: `<how to detect early>`
  Recovery: `<recovery action>`
- Failure mode: `<mode>`
  Detection: `<how to detect early>`
  Recovery: `<recovery action>`

12. **Security, Privacy, Compliance**
- Applicable requirements: `<list>`
- Enforcement in this skill: `<controls>`
- Never do:
  - `<never rule>`
  - `<never rule>`

13. **Examples**
Happy path:
1. `<step>`
2. `<step>`
3. `<outcome>`

Edge case:
1. `<trigger>`
2. `<decision>`
3. `<safe outcome>`

14. **Change Log**
- `YYYY-MM-DD`: `vX.Y.Z` - Initial version. Derived from `agents/<path>`.
