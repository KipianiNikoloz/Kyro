# Testing and QA Strategy
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `testing_qa_agent`

## Purpose
Define required tests for correctness, contract stability, and regression safety.

## Scope
- Unit, integration, contract, and UI tests.
- Golden conversation regression tests for orchestration.
- Definition of Done checklists per change category.

## Non-goals
- Chasing 100% coverage without signal.

## Key decisions
- Core deterministic logic must have strong unit tests.
- Contract tests are mandatory for API/SSE/action envelope behavior.
- Every bug fix must include regression coverage.
- Golden conversation tests are required for orchestration changes.

## Required test matrix
| Layer | Required tests |
|---|---|
| Tools | deterministic outputs, schema validation, edge cases |
| API integration | auth, user scoping, CRUD, apply rollback/idempotency |
| Contracts | REST schema + SSE event shape/order |
| Orchestration | golden conversation behavior checks |
| Frontend | diff rendering, confirmation flow, error/loading states, accessibility |
| Optional E2E | chat -> diff -> apply happy path |

## Mandatory tests
- Nutrition targets calculator.
- Fitness progression generation rules.
- Action schema validation for all domains.
- Safety mode gating that blocks mutating actions.

## Golden conversation format
Suggested location:
- `services/api/tests/golden_conversations/nutrition/*.yaml`
- `services/api/tests/golden_conversations/fitness/*.yaml`
- `services/api/tests/golden_conversations/health/*.yaml`

Example:
```yaml
id: nutrition_swap_lunch_low_sodium
domain: nutrition
input:
  message: "Can you lower sodium at lunch this week?"
  profile_fixture: profile_basic_weight_loss
  plan_fixture: nutrition_plan_week1
expected:
  safety_mode: normal
  action_types: [swap_meal]
  requires_confirmation: true
  citations_min: 1
  diff_present: true
```

## Checklists
### Definition of Done checklists
### Endpoint changes
- [ ] Integration tests cover auth + authorization + validation.
- [ ] Contract tests cover request/response and error shapes.
- [ ] Apply rollback behavior tested when relevant.

### Tool changes
- [ ] Determinism tests added/updated.
- [ ] Invalid input and edge cases tested.
- [ ] Schema compatibility tested.

### UI changes
- [ ] Loading/empty/error states tested.
- [ ] Diff preview + apply confirmation tested.
- [ ] Accessibility interactions tested.

### RAG changes
- [ ] Metadata and chunking validation tests added.
- [ ] Retrieval domain filter tests added.
- [ ] Citation mapping tests added.

### Safety changes
- [ ] Classifier mode tests (`normal`, `restricted_read_only`, `refuse`).
- [ ] Mutating-tool restriction tests.
- [ ] Refusal template coverage tests.

## CI expectations
Minimum checks:
- lint
- typecheck
- tests

## Examples
- Example bugfix workflow:
1. Add failing test reproducing bug.
2. Implement fix.
3. Add regression and contract updates.
4. Confirm no golden conversation regressions.

## Related docs
- [`CODING_STANDARDS.md`](./CODING_STANDARDS.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md)
- [`FRONTEND_UI.md`](./FRONTEND_UI.md)
- [`SECURITY.md`](./SECURITY.md)
