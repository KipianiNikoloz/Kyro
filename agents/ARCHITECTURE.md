# MVP Architecture Source of Truth
Version: 1.0.1
Last Updated: 2026-02-28
Owner Role: `platform_architect`

## Purpose
Define the canonical MVP architecture, boundaries, and implementation sequence.

## Scope
- Frontend, backend, storage, orchestration, RAG, safety, and observability.
- Non-negotiable interaction pattern and domain tool model.

## Non-goals
- Full microservice decomposition in MVP.
- Multi-region deployment design.

## Key decisions
- Backend is a FastAPI modular monolith with strict boundaries.
- Chat responses can propose typed actions; plan mutation only happens after user confirmation.
- Backend computes diffs; frontend previews and applies transactionally.
- LLM orchestrates/explains; deterministic/numeric logic belongs in tools.
- RAG uses curated docs only in MVP.

## Architecture diagram
```text
+--------------------------------------------------------------------------------------+
|                                     Next.js Web                                      |
|--------------------------------------------------------------------------------------|
| Public: Landing | Pricing | FAQ                                                      |
| Auth App Shell: /nutrition | /fitness | /health                                      |
| Shared UI: Profile Panel | Plan Builder/Editor | Chat Panel (stream + diff + apply) |
+-----------------------------------------+--------------------------------------------+
                                          |
                                          | HTTPS (REST + SSE)
                                          v
+--------------------------------------------------------------------------------------+
|                             FastAPI Modular Monolith                                 |
|--------------------------------------------------------------------------------------|
| modules/auth | profiles | nutrition | fitness | health | chat | actions | rag | safety |
| ai/agents: nutrition_agent, fitness_agent, health_agent                              |
| ai/tools: nutrition, fitness, health (Pydantic schemas + deterministic logic)        |
| ai/prompts: domain prompts + shared policy                                            |
+-----------------------------------------+--------------------------------------------+
                                          |
                     +--------------------+--------------------+
                     |                                         |
                     v                                         v
         +-----------------------------+           +-----------------------------+
         | PostgreSQL + pgvector       |           | Curated Markdown Content    |
         | users/plans/chat/audit/rag  |           | content/{nutrition,fitness, |
         | system of record            |           | health,policy}/*.md         |
         +-----------------------------+           +-----------------------------+
```

## High-level architecture
### Frontend (Next.js)
Public:
- Landing page
- Pricing
- FAQ

Authenticated app shell:
- `/nutrition`
- `/fitness`
- `/health`

Shared components:
- Profile panel (metrics + constraints)
- Plan builder/editor (structured UI)
- Chat panel (streaming + actions diff)

### Backend (FastAPI modular monolith)
Single service with modules:
- `auth` (session/JWT)
- `profiles`
- `nutrition`
- `fitness`
- `health`
- `chat` (conversations, streaming)
- `ai_orchestrator` (LangChain agents, tool execution, RAG retrieval)
- `rag` (ingestion + retrieval)
- `safety` (policies, red flags, refusal templates)
- `actions` (transactional apply orchestration)

### Storage
- PostgreSQL (system of record):
  - users/profile
  - plans (nutrition/fitness/health)
  - chat logs + tool calls + action logs
  - curated docs metadata
- pgvector in Postgres for embeddings
- Optional later: object storage for exports

## Core interaction pattern (non-negotiable)
Chat is not just text. Each agent can propose typed actions that mutate plan state.

Response envelope (backend -> frontend):
- `assistant_text` (streamed)
- `citations[]`
- `proposed_actions[]` (JSON, validated)
- `plan_diff` (optional preview, computed by backend)
- `requires_confirmation` (`true` by default for mutations)

Frontend behavior:
1. Show message + citations.
2. Render diff preview.
3. User clicks Apply.
4. Backend executes actions transactionally and returns updated plan + diff.

## Domain agents + tools (LangChain)
Agents:
- `nutrition_agent` (meal plan generation + edits)
- `fitness_agent` (detailed progression programming + edits)
- `health_agent` (sleep/habits optimization + edits)
- Optional router, or deterministic route by page/domain.

Tooling strategy:
- LLM orchestrates/edits/explains.
- Numeric/programmatic correctness lives in tools.
- RAG provides grounded guidance and citations.
- Tools are strict Pydantic schemas. LangChain calls tools; FastAPI executes functions.

Baseline tools:
- Nutrition:
  - `ComputeNutritionTargets(profile) -> targets`
  - `GenerateMealPlan(profile, targets, preferences, duration_days=7) -> meals_json`
  - `SwapMeal(plan_id, day, slot, replacement_constraints) -> updated`
  - `AdjustMacros(plan_id, protein_delta, carbs_delta, fat_delta) -> updated`
  - `GenerateShoppingList(meals_json) -> shopping_list_json`
- Fitness:
  - `GenerateTrainingProgram(profile, goal, days_per_week, equipment, duration_weeks=4) -> program_json`
  - `ProgressionStep(program_json, week, ruleset) -> program_json`
  - `SwapExercise(plan_id, day, from_exercise, to_exercise, reason) -> updated`
  - `AdjustVolume(plan_id, week, muscle_group, delta_sets) -> updated`
  - `AdjustIntensity(plan_id, week, lift, target_rpe_or_percent) -> updated`
- Health:
  - `RecommendSleepWindow(profile, constraints) -> sleep_window_json`
  - `ProposeHabits(profile, focus_areas) -> habits_json`
  - `ScheduleHabit(plan_id, habit_id, schedule) -> updated`

All tools MUST validate inputs, be deterministic where practical, and return structured output for diff computation.

## RAG template (curated docs only)
Content format in repo:
- `content/nutrition/*.md`
- `content/fitness/*.md`
- `content/health/*.md`
- `content/policy/*.md`

Doc header metadata required:
- `doc_id`, `domain`, `version`, `last_updated`, optional `tags`

Ingestion pipeline:
- Chunk docs (~300-800 tokens, overlap ~80-120).
- Embed/store in Postgres pgvector (`rag_chunk`).
- Store metadata: domain, tags, source path, heading anchors.

Runtime retrieval:
- Build query from user message + profile constraints summary + current plan summary.
- Retrieve top-k by domain (`k ~ 8`).
- Optional rerank later.
- Return chunks + citations to agent.

Citation policy:
- Non-trivial guidance SHOULD include at least one citation when relevant chunks exist.

## Data model (MVP tables)
Users/profile:
- `users(id, email, password_hash, created_at)`
- `user_profile(user_id PK, height_cm, weight_kg, age, sex_optional, activity_level, goals_json, constraints_json, preferences_json, updated_at)`

Plans:
- `nutrition_plan(id, user_id, name, target_calories, target_macros_json, meals_json, shopping_list_json, created_at, updated_at)`
- `fitness_plan(id, user_id, name, goal, weeks, schedule_json, program_json, created_at, updated_at)`
- `health_plan(id, user_id, name, sleep_window_json, habits_json, created_at, updated_at)`

Chat + audit:
- `conversation(id, user_id, domain, created_at)`
- `message(id, conversation_id, role, content, created_at)`
- `tool_call(id, conversation_id, message_id, tool_name, tool_args_json, tool_result_json, created_at)`
- `action_log(id, user_id, domain, plan_id, actions_json, applied_by, created_at)`

RAG:
- `rag_doc(id, doc_id, domain, title, version, source_path, last_indexed_at)`
- `rag_chunk(id, rag_doc_id, chunk_index, heading, content, embedding vector, tags_json)`

## API contract (MVP)
Auth:
- `POST /auth/signup`
- `POST /auth/login`
- `POST /auth/logout`
- `GET /auth/me`

Profile:
- `GET /profile`
- `PUT /profile`

Nutrition:
- `GET /nutrition/plan`
- `POST /nutrition/plan`
- `PUT /nutrition/plan/{id}`
- `POST /nutrition/plan/{id}/export` (optional later)

Fitness:
- `GET /fitness/plan`
- `POST /fitness/plan`
- `PUT /fitness/plan/{id}`

Health:
- `GET /health/plan`
- `POST /health/plan`
- `PUT /health/plan/{id}`

Chat:
- `POST /chat/{domain}/message`
  - Body: `{conversation_id?, message, context: {plan_id?}}`
  - SSE events: `assistant_token`, `citations`, `proposed_actions`, `safety_flags`

Apply actions:
- `POST /actions/{domain}/apply`
  - Body: `{plan_id, actions[]}`
  - Transactional, validates constraints, writes audit log, returns updated plan + diff

RAG admin:
- `POST /rag/reindex` (protected)

## Safety boundary (wellness coaching only)
Policy:
- No diagnosis, treatment plans, or medication advice.

Hard refusal categories include:
- self-harm
- eating disorder coaching
- extreme unsafe deficits
- steroid cycles

Hook:
- `safety.classify(message, profile_context) -> flags`
- On flags:
  - restrict tools (read-only mode)
  - inject refusal template
  - log event

## Observability + evaluation
- Log latency by stage: retrieval, LLM, tool execution.
- Log tool success/failure.
- Log apply failures + reasons.
- Store golden conversations for regression tests.
- Unit tests required for nutrition targets, fitness progression rules, and action schema validation.

## Suggested repo layout
```text
repo/
  apps/
    web/
      app/
        (public)/
        (auth)/
        (app)/
          nutrition/
          fitness/
          health/
      components/
      lib/api.ts
  services/
    api/
      app/
        main.py
        core/
        modules/
          auth/
          profiles/
          nutrition/
          fitness/
          health/
          chat/
          actions/
          rag/
          safety/
        ai/
          agents/
            nutrition_agent.py
            fitness_agent.py
            health_agent.py
          tools/
            nutrition.py
            fitness.py
            health.py
          prompts/
            nutrition.system.md
            fitness.system.md
            health.system.md
            shared.policy.md
      alembic/
        versions/
  content/
    nutrition/
    fitness/
    health/
    policy/
  infra/
    docker-compose.yml
    Dockerfile.web
    Dockerfile.api
```

## Implementation sequence (fastest path)
1. Auth + profile CRUD + Postgres schema.
2. Nutrition page: targets tool, 7-day plan tool, chat -> proposed actions -> apply.
3. Fitness page: 4-week program tool with progression, swap/adjust tools.
4. Health page: sleep + habits tools.
5. RAG ingestion/retrieval per domain + citations in UI.
6. Safety classifier + refusal templates + logging.

## Checklists
- [ ] Boundaries remain clear between modules, orchestration, and tools.
- [ ] Confirmation-before-mutation pattern preserved.
- [ ] Backend diff preview exists for mutable actions.
- [ ] Contracts, schema, tests, and logs updated together.

## Examples
- Example flow:
1. User asks in `/nutrition` to lower sodium lunches.
2. Agent proposes `swap_meal` actions + citations.
3. Backend streams `plan_diff` preview.
4. User confirms apply.
5. Backend applies transactionally and logs action.

## Related docs
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`DATA_MODEL.md`](./DATA_MODEL.md)
- [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md)
- [`RAG.md`](./RAG.md)
- [`SAFETY.md`](./SAFETY.md)
- [`BACKEND_API.md`](./BACKEND_API.md)
