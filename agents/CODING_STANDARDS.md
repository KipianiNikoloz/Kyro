# Coding Standards (Python + TypeScript)
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `documentation_maintainer`

## Purpose
Define explicit engineering standards for readability, determinism, maintainability, and production readiness.

## Scope
- Python (FastAPI) and TypeScript (Next.js) standards.
- Documentation and testing expectations.
- Recommended tooling and CI gates.

## Non-goals
- Overengineering with heavy abstractions.
- Clever/meta code patterns.

## Key decisions
- Prefer Zen of Python simplicity and explicitness.
- Type hints and strict typing are mandatory.
- Deterministic tool behavior is required where possible.
- Bug fixes require regression tests.
- Changes must preserve backward compatibility or include migration steps.

## General rules
- MUST keep modules/functions straightforward.
- MUST avoid unnecessary abstraction and premature generalization.
- MUST keep contracts stable and error handling explicit.
- SHOULD add small targeted comments only when logic is not obvious.

## Python standards (FastAPI)
- MUST type-hint public functions.
- MUST use Pydantic models for request/response/tool schemas.
- MUST keep deterministic tool functions when feasible.
- MUST use structured logging.
- MUST return structured error responses.

## TypeScript standards (Next.js)
- MUST use strict TS mode.
- MUST avoid `any` except narrowly justified boundaries.
- SHOULD validate runtime payloads (recommended: Zod or equivalent).
- MUST keep state transitions explicit in chat/SSE/apply flows.

## Maintainability rules
- MUST not break existing behavior without explicit migration/docs.
- MUST add regression tests for bug fixes.
- SHOULD keep reusable utilities minimal and justified.

## Documentation expectations
- Each module SHOULD have a short purpose/header.
- API endpoints MUST have request/response examples.
- Tool schemas MUST include examples and edge cases.

## Testing and quality tooling
Recommended Python:
- `ruff`
- `black`
- `mypy`
- `pytest`

Recommended TS:
- `eslint`
- `prettier`
- `typecheck`
- `vitest` or `jest`
- `playwright` (optional)

CI expectations:
- PRs SHOULD run lint + typecheck + tests.

## Checklists
- [ ] Simplicity and readability preserved.
- [ ] Type hints/strict types present.
- [ ] Validation and structured errors in place.
- [ ] Regression coverage added for changed behavior.
- [ ] Docs updated for contract/schema changes.

## Examples
- Python deterministic tool signature:
```python
from pydantic import BaseModel

class Targets(BaseModel):
    kcal: int
    protein_g: int
    carbs_g: int
    fat_g: int


def compute_targets(weight_kg: float, activity_level: str) -> Targets:
    kcal = int(weight_kg * 30)
    return Targets(kcal=kcal, protein_g=int(weight_kg * 2), carbs_g=int(weight_kg * 3), fat_g=int(weight_kg))
```

## Related docs
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`FRONTEND_UI.md`](./FRONTEND_UI.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
