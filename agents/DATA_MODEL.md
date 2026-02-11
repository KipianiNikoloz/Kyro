# Data Model and JSON Conventions
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `backend_api_agent`

## Purpose
Define the MVP PostgreSQL schema and JSON field contracts for stable persistence and diff computation.

## Scope
- Canonical table list.
- JSON conventions for plan fields.
- Migration and compatibility rules.

## Non-goals
- Complete SQL migration files.
- Data warehouse or analytics schema.

## Key decisions
- PostgreSQL is the system of record.
- pgvector in Postgres stores embeddings.
- JSON fields MUST be versioned and deterministic.
- Apply path MUST write auditable logs and support idempotency.

## Canonical tables
### Users/profile
- `users(id, email, password_hash, created_at)`
- `user_profile(user_id PK, height_cm, weight_kg, age, sex_optional, activity_level, goals_json, constraints_json, preferences_json, updated_at)`

### Plans
- `nutrition_plan(id, user_id, name, target_calories, target_macros_json, meals_json, shopping_list_json, created_at, updated_at)`
- `fitness_plan(id, user_id, name, goal, weeks, schedule_json, program_json, created_at, updated_at)`
- `health_plan(id, user_id, name, sleep_window_json, habits_json, created_at, updated_at)`

### Chat/audit
- `conversation(id, user_id, domain, created_at)`
- `message(id, conversation_id, role, content, created_at)`
- `tool_call(id, conversation_id, message_id, tool_name, tool_args_json, tool_result_json, created_at)`
- `action_log(id, user_id, domain, plan_id, actions_json, applied_by, created_at)`

### RAG
- `rag_doc(id, doc_id, domain, title, version, source_path, last_indexed_at)`
- `rag_chunk(id, rag_doc_id, chunk_index, heading, content, embedding vector, tags_json)`

## Required constraints
- `users.email` MUST be unique.
- All domain plan tables MUST have FK `user_id -> users.id`.
- `conversation.user_id` MUST scope chat ownership.
- `rag_doc.doc_id` MUST be unique.
- `rag_chunk.rag_doc_id` MUST FK to `rag_doc.id`.
- Recommended apply idempotency unique key: `(user_id, domain, plan_id, idempotency_key)`.

## JSON conventions
Global rules:
- MUST include `schema_version` for long-lived JSON documents.
- MUST use snake_case keys.
- MUST keep deterministic ordering for ordered lists.
- MUST avoid secrets in JSON fields.

### `nutrition_plan.meals_json`
```json
{
  "schema_version": "1.0",
  "duration_days": 7,
  "days": [
    {
      "day_index": 1,
      "date": "2026-02-10",
      "slots": {
        "breakfast": {
          "recipe_template": "Greek Yogurt Bowl",
          "portion_multiplier": 1.0,
          "macro_estimate": {"kcal": 420, "protein_g": 34, "carbs_g": 41, "fat_g": 12}
        }
      }
    }
  ]
}
```

### `fitness_plan.program_json`
```json
{
  "schema_version": "1.0",
  "duration_weeks": 4,
  "weeks": [
    {
      "week": 1,
      "sessions": [
        {
          "day": "Mon",
          "focus": "Lower Body",
          "exercises": [
            {"name": "Back Squat", "sets": 4, "reps": "5", "target_rpe": 7}
          ]
        }
      ]
    }
  ],
  "constraints": {
    "equipment": ["barbell", "dumbbell"],
    "injuries": [],
    "time_cap_minutes": 60
  },
  "substitutions": [
    {"from_exercise": "Back Squat", "to_exercise": "Goblet Squat", "reason": "limited rack access"}
  ]
}
```

### `health_plan.habits_json`
```json
{
  "schema_version": "1.0",
  "habits": [
    {
      "habit_id": "habit_wind_down_1",
      "name": "30-minute wind-down",
      "focus_area": "sleep",
      "schedule": {"days": ["Mon", "Tue", "Wed", "Thu", "Fri"], "time": "22:00"},
      "status": "active"
    }
  ]
}
```

## Migration policy
- Prefer additive changes first.
- Breaking JSON/schema changes require migration steps and rollback notes.
- Bugfix behavior changes require regression tests.
- Backfills SHOULD be idempotent.

## Checklists
- [ ] New/changed fields documented.
- [ ] Constraints and ownership checks preserved.
- [ ] JSON schema versions updated when needed.
- [ ] Migration compatibility documented.
- [ ] Contract and regression tests updated.

## Examples
- Example: adding optional `rest_day_notes` to program JSON.
1. Add as optional in `schema_version` `1.1`.
2. Keep parser backward-compatible with `1.0`.
3. Update tests and contract examples.

## Related docs
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
- [`EVOLUTION.md`](./EVOLUTION.md)
