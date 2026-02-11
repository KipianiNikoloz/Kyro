# Contracts: API, SSE, Action Envelope, and Plan Diff
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `backend_api_agent`

## Purpose
Define stable contracts between frontend, backend, and AI orchestration for chat, actions, and apply transactions.

## Scope
- REST endpoint contract summary.
- SSE stream event shapes.
- Proposed action schema by domain.
- Plan diff schema and rendering rules.
- Idempotency and partial failure behavior.

## Non-goals
- Full generated OpenAPI document.
- Internal ORM implementation details.

## Key decisions
- Mutations MUST require confirmation (`requires_confirmation=true` by default).
- Backend MUST compute `plan_diff` preview for mutable action proposals.
- `/actions/{domain}/apply` MUST be all-or-nothing transactional.
- Idempotency keys MUST prevent duplicate applies.
- Breaking contract changes require ADR.

## Endpoint summary
| Area | Method | Path | Notes |
|---|---|---|---|
| Auth | POST | `/auth/signup` | Create user |
| Auth | POST | `/auth/login` | Start session/JWT |
| Auth | POST | `/auth/logout` | End session |
| Auth | GET | `/auth/me` | Current user |
| Profile | GET | `/profile` | Read profile |
| Profile | PUT | `/profile` | Update profile |
| Nutrition | GET | `/nutrition/plan` | Get/list plans |
| Nutrition | POST | `/nutrition/plan` | Create plan |
| Nutrition | PUT | `/nutrition/plan/{id}` | Structured update |
| Nutrition | POST | `/nutrition/plan/{id}/export` | Optional later |
| Fitness | GET | `/fitness/plan` | Get/list plans |
| Fitness | POST | `/fitness/plan` | Create plan |
| Fitness | PUT | `/fitness/plan/{id}` | Structured update |
| Health | GET | `/health/plan` | Get/list plans |
| Health | POST | `/health/plan` | Create plan |
| Health | PUT | `/health/plan/{id}` | Structured update |
| Chat | POST | `/chat/{domain}/message` | SSE stream |
| Actions | POST | `/actions/{domain}/apply` | Transactional apply |
| RAG admin | POST | `/rag/reindex` | Protected internal |

## Chat request contract
`POST /chat/{domain}/message`

Request:
```json
{
  "conversation_id": "optional-string",
  "message": "user text",
  "context": {
    "plan_id": "optional-string"
  }
}
```

Rules:
- `domain` MUST be `nutrition`, `fitness`, or `health`.
- `message` MUST be non-empty and bounded by configured length.
- `plan_id` MUST belong to authenticated user when present.

## SSE contract
### Event types
| Event | Cardinality | Description |
|---|---|---|
| `assistant_token` | many | Streamed assistant text token/chunk |
| `citations` | 0..1 | Final citations array |
| `proposed_actions` | 0..1 | Final proposed typed actions |
| `plan_diff` | 0..1 | Backend-computed diff preview |
| `safety_flags` | 0..many | Safety mode/flags |
| `error` | 0..1 | Terminal stream error |
| `done` | exactly 1 on success | Stream completion marker |

### SSE payload example
```text
event: assistant_token
data: {"conversation_id":"conv_123","token":"Based on your profile, "}

event: assistant_token
data: {"conversation_id":"conv_123","token":"I can swap two lunches to reduce sodium."}

event: citations
data: {"citations":[{"doc_id":"nutrition.sodium-basics","chunk_id":"chk_7","title":"Sodium Basics","source_path":"content/nutrition/sodium-basics.md","anchor":"#safer-targets"}]}

event: proposed_actions
data: {"requires_confirmation":true,"proposed_actions":[{"action_id":"act_1","domain":"nutrition","action_type":"swap_meal","summary":"Swap Tuesday lunch for lower sodium option","requires_confirmation":true,"payload":{"plan_id":"np_1","day":"2026-02-17","slot":"lunch","replacement_constraints":{"max_sodium_mg":700}},"preconditions":["plan_exists","slot_exists"],"schema_version":"1.0"}]}

event: plan_diff
data: {"domain":"nutrition","plan_id":"np_1","summary":"1 meal changed","changes":[{"path":"/days/1/slots/lunch","op":"replace","before":{"recipe_template":"Turkey Wrap"},"after":{"recipe_template":"Grilled Chicken Bowl"},"reason":"Reduce sodium"}],"impact":{"kcal_delta":-40,"protein_g_delta":5,"sodium_mg_delta":-480},"constraint_status":"valid","schema_version":"1.0"}

event: done
data: {"conversation_id":"conv_123"}
```

## Canonical response envelope (frontend assembled)
```json
{
  "assistant_text": "string",
  "citations": [],
  "proposed_actions": [],
  "plan_diff": {},
  "requires_confirmation": true
}
```

Rules:
- `assistant_text` is concatenated from `assistant_token` events.
- `proposed_actions` is required for any mutation request.
- `plan_diff` SHOULD be provided for all mutable action proposals.

## Action envelope spec
Common shape:
```json
{
  "action_id": "unique-string",
  "domain": "nutrition | fitness | health",
  "action_type": "domain-specific discriminator",
  "summary": "human-readable summary",
  "requires_confirmation": true,
  "payload": {},
  "preconditions": [],
  "schema_version": "1.0"
}
```

Validation requirements:
- MUST use strict Pydantic discriminated unions.
- MUST reject unknown fields and invalid types.
- MUST require domain-specific payload fields.
- SHOULD limit action count per response (recommended max: 10).

### Nutrition proposed_actions example
```json
[
  {
    "action_id": "act_nut_001",
    "domain": "nutrition",
    "action_type": "swap_meal",
    "summary": "Swap Wednesday dinner for higher-protein option",
    "requires_confirmation": true,
    "payload": {
      "plan_id": "nut_plan_42",
      "day": "2026-02-18",
      "slot": "dinner",
      "replacement_constraints": {
        "protein_min_g": 45,
        "max_prep_minutes": 25
      }
    },
    "preconditions": ["plan_exists", "slot_exists"],
    "schema_version": "1.0"
  }
]
```

### Fitness proposed_actions example
```json
[
  {
    "action_id": "act_fit_019",
    "domain": "fitness",
    "action_type": "adjust_volume",
    "summary": "Reduce quad volume by 2 sets in week 2",
    "requires_confirmation": true,
    "payload": {
      "plan_id": "fit_plan_7",
      "week": 2,
      "muscle_group": "quads",
      "delta_sets": -2
    },
    "preconditions": ["plan_exists", "week_in_range"],
    "schema_version": "1.0"
  }
]
```

### Health proposed_actions example
```json
[
  {
    "action_id": "act_health_003",
    "domain": "health",
    "action_type": "set_sleep_window",
    "summary": "Move target sleep window to 22:45-06:45",
    "requires_confirmation": true,
    "payload": {
      "plan_id": "health_plan_9",
      "sleep_window": {
        "bedtime": "22:45",
        "wake_time": "06:45",
        "timezone": "America/New_York"
      }
    },
    "preconditions": ["plan_exists"],
    "schema_version": "1.0"
  }
]
```

## Plan diff structure
```json
{
  "domain": "nutrition",
  "plan_id": "nut_plan_42",
  "summary": "2 lunches swapped, macros slightly adjusted",
  "changes": [
    {
      "path": "/days/2/slots/lunch",
      "op": "replace",
      "before": {"recipe_template": "Ham Sandwich"},
      "after": {"recipe_template": "Chicken Quinoa Bowl"},
      "reason": "Lower sodium and higher protein"
    }
  ],
  "impact": {
    "kcal_delta": -60,
    "protein_g_delta": 10,
    "carbs_g_delta": -8,
    "fat_g_delta": 2
  },
  "constraint_status": "valid",
  "schema_version": "1.0"
}
```

Diff rules:
- `path` MUST use JSON Pointer style.
- `op` MUST be one of `add`, `remove`, `replace`.
- Diff MUST be deterministic for same plan snapshot + same action input.
- Frontend MUST render before/after and reason clearly.

## Apply contract
`POST /actions/{domain}/apply`

Request:
```json
{
  "plan_id": "string",
  "actions": [],
  "idempotency_key": "uuid-string"
}
```

Success response:
```json
{
  "status": "applied",
  "domain": "nutrition",
  "plan_id": "nut_plan_42",
  "updated_plan": {},
  "applied_actions": [],
  "plan_diff": {},
  "action_log_id": "log_123",
  "idempotent_replay": false
}
```

## Idempotency policy
- `idempotency_key` MUST be required.
- Backend MUST persist `(user_id, domain, plan_id, idempotency_key, payload_hash)`.
- Same key + same payload MUST return previous success response.
- Same key + different payload MUST return `409`.

## Partial failure policy
- Apply MUST run in a single DB transaction.
- If any action fails, ALL mutations MUST roll back.
- Failure response MUST include per-action details.

Failure example:
```json
{
  "error": {
    "code": "ACTION_VALIDATION_FAILED",
    "message": "One or more actions are invalid.",
    "details": [
      {
        "action_id": "act_fit_019",
        "field": "week",
        "reason": "Week 6 out of range for 4-week program"
      }
    ]
  }
}
```

## Checklists
- [ ] All changed contracts documented and versioned.
- [ ] Strict schema validation in place.
- [ ] SSE event order and shape tested.
- [ ] Diff schema deterministic and render-safe.
- [ ] Apply endpoint transactional + idempotent.

## Examples
- Example: safe mutation flow.
1. Assistant proposes `adjust_macros`.
2. Backend streams `plan_diff`.
3. User confirms.
4. Apply executes transactionally with `idempotency_key`.
5. Action log records actor, payload, and result.

## Related docs
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`FRONTEND_UI.md`](./FRONTEND_UI.md)
- [`DATA_MODEL.md`](./DATA_MODEL.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
- [`SECURITY.md`](./SECURITY.md)
