# AI Orchestration: Agents, Tools, and Boundaries
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `ai_orchestration_agent`

## Purpose
Define how the LLM orchestration layer collaborates with deterministic tools and FastAPI modules.

## Scope
- Domain routing strategy.
- Boundaries between agents, tools, and modules.
- Safety gates and structured output requirements.

## Non-goals
- Vendor-locked prompt engineering patterns.
- Embedding domain formulas in prompts.

## Key decisions
- LLM orchestrates, explains, and edits.
- Deterministic numeric/program logic MUST live in tools.
- FastAPI modules own persistence, auth, and transactions.
- Orchestrator MUST validate typed action output before streaming final actions.

## Boundaries
| Layer | Owns | Must not own |
|---|---|---|
| Agents (`nutrition_agent`, `fitness_agent`, `health_agent`) | Intent interpretation, explanation, tool selection | Direct DB mutation |
| Tools (`ai/tools/*.py`) | Deterministic calculations and structured transformations | Auth/session logic |
| FastAPI modules (`modules/*`) | Validation, authorization, persistence, transactions | LLM prompt behavior |
| Orchestrator (`ai_orchestrator`) | Context assembly, retrieval, tool invocation, stream composition | Hidden domain math or state mutation |

## Orchestration sequence
1. Receive `POST /chat/{domain}/message`.
2. Validate auth + domain + ownership context.
3. Fetch profile and current plan summary.
4. Run `safety.classify(message, profile_context)`.
5. If safe, retrieve domain RAG chunks.
6. Run domain agent with message/context/chunks/tool schemas.
7. Validate `proposed_actions` against strict schemas.
8. Compute `plan_diff` preview via backend dry-run.
9. Stream `assistant_token`, `citations`, `proposed_actions`, `plan_diff`, and `done`.
10. Persist conversation/tool-call logs.

## Leakage prevention rules
- Calorie formulas, progression math, and schedule logic MUST stay in tools.
- Orchestrator MUST never apply actions directly.
- Prompts MAY define style and policy but MUST NOT define source-of-truth calculations.
- Domain modules perform final validation at apply time.

## Determinism and error handling
- Tools SHOULD be deterministic for identical inputs.
- Non-deterministic outputs MUST include provenance fields (`seed`, `model_version`, etc.) if used.
- Tool call failures MUST return structured errors and never partially mutate plan state.
- Unsafe contexts MUST force restricted/read-only or refusal mode before mutation proposals.

## Checklists
- [ ] Domain routing explicit and validated.
- [ ] Safety gate runs before mutable tool paths.
- [ ] Action schemas strictly validated.
- [ ] No direct plan mutation in orchestrator.
- [ ] Diff preview produced for mutable proposals.

## Examples
- Example: exercise substitution request.
1. Agent chooses `SwapExercise` tool.
2. Tool returns structured updated program fragment.
3. Backend computes diff preview.
4. User confirms apply.
5. Apply endpoint commits transaction and audit log.

## Related docs
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`RAG.md`](./RAG.md)
- [`SAFETY.md`](./SAFETY.md)
