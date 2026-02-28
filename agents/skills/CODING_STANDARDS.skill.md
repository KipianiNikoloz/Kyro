# Engineering Standards Enforcement Skill

1. **Skill Name**
- `engineering-standards-enforcement`

2. **Purpose**
Apply explicit Python and TypeScript coding standards that maximize readability, determinism, maintainability, and safe evolution across backend and frontend codebases.

3. **Scope**
In-scope items:
- Python/FastAPI code quality and typing rules.
- TypeScript/Next.js strict typing and state-transition clarity.
- Documentation expectations for APIs and tool schemas.
- Quality tooling and CI minimum gates.

Out-of-scope items:
- Heavy abstraction patterns for speculative reuse.
- Clever/meta programming that reduces maintainability.

4. **Inputs & Preconditions**
Required inputs:
- `agents/CODING_STANDARDS.md`
- Changed Python/TypeScript files.
- Lint/typecheck/test outputs.

Assumptions:
- Strict typing configuration can be enforced in project configs.
- Tool behavior should be deterministic where feasible.

Constraints:
- Bug fixes require regression tests.
- Backward compatibility must be preserved or migrated explicitly.

5. **Definitions**
- `Deterministic behavior`: Same inputs produce same outputs unless provenance is documented.
- `Strict typing`: No implicit loose typing at core boundaries.
- `Structured errors`: Predictable machine-consumable error format.

6. **Principles & Policies (Normative)**
- MUST prefer simple, explicit modules/functions and avoid premature abstraction. Source: `agents/CODING_STANDARDS.md#General rules`
- MUST keep contracts stable and error handling explicit. Source: `agents/CODING_STANDARDS.md#General rules`
- MUST type-hint public Python functions and use Pydantic schemas. Source: `agents/CODING_STANDARDS.md#Python standards (FastAPI)`
- MUST use strict TypeScript mode and avoid `any` unless narrowly justified. Source: `agents/CODING_STANDARDS.md#TypeScript standards (Next.js)`
- MUST keep chat/SSE/apply state transitions explicit in frontend code. Source: `agents/CODING_STANDARDS.md#TypeScript standards (Next.js)`
- MUST add regression tests for bug fixes and document migrations for behavior changes. Source: `agents/CODING_STANDARDS.md#Maintainability rules`

Conflicts:
- No direct conflict; ambiguity exists on acceptable `any` boundary breadth and should be documented inline when unavoidable.

7. **Standard Operating Procedure (SOP)**
1. Classify changed code by language and runtime boundary (API, tool, UI state, schema).
2. Apply relevant mandatory standards (typing, schema validation, determinism, explicit errors).
3. Add targeted comments only where logic is non-obvious.
4. Update docs/examples for endpoint/tool schema changes.
5. Run lint, typecheck, and tests; add regression coverage for bug fixes.
6. Stop if compatibility impact is undocumented or strict-typing requirements are bypassed.

Fast path:
- Small internal refactor with unchanged behavior.
- Validate readability/typing and run local quality checks.

Full compliance path:
- Behavior or contract-affecting change.
- Add/update docs, regression tests, and migration steps.

8. **Checklists**
Pre-flight checklist:
- [ ] Changed files categorized by language and boundary.
- [ ] Compatibility and regression risk assessed.

Execution checklist:
- [ ] Required typing and validation patterns applied.
- [ ] Determinism and error handling requirements enforced.

Review checklist:
- [ ] No unjustified abstractions or loose typing introduced.
- [ ] API/tool docs updated where schemas changed.

Release/Completion checklist:
- [ ] Lint + typecheck + tests pass.
- [ ] Regression tests included for bug fixes.

9. **Deliverables & Artifacts**
- Updated code aligned to standards.
- Test and static-analysis evidence (`lint`, `typecheck`, `tests`).
- Documentation updates for changed endpoint/tool schemas.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "MUST|strict|deterministic|regression" agents/CODING_STANDARDS.md`
- `rg -n "Python standards|TypeScript standards|CI expectations" agents/CODING_STANDARDS.md`
- `rg -n "engineering-standards-enforcement" agents/skills/CODING_STANDARDS.skill.md`

Pass criteria:
- Code satisfies mandatory typing/validation/error-handling standards.
- Regression coverage exists for behavioral bug fixes.

Fail criteria:
- New loose typing/implicit state transitions at critical boundaries.
- Contract or behavior changes without docs/tests/migration updates.

11. **Failure Modes & Recovery**
- Failure mode: quick fix introduces hidden side effects via abstraction.
  Detection: readability declines and tests fail to isolate behavior.
  Recovery: simplify function boundaries and add explicit tests.
- Failure mode: schema changes without runtime validation updates.
  Detection: runtime accepts malformed payloads.
  Recovery: tighten validators, update examples, add negative tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: explicit boundary validation, safe logging, predictable state changes.
- Enforcement in this skill: strict typing + structured error + regression gates.
- Never do:
  - Use `any` broadly to bypass type constraints.
  - Rely on undocumented implicit behavior for mutation flows.

13. **Examples**
Happy path:
1. Update tool function signature with stronger types.
2. Add Pydantic model and deterministic tests.
3. Lint/typecheck/tests pass with docs updated.

Edge case:
1. Urgent frontend fix proposes mutable global state with `any` payloads.
2. Skill blocks merge until explicit typed state transitions are restored.
3. Add regression test for prior bug and verify contract compatibility.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/CODING_STANDARDS.md`.
