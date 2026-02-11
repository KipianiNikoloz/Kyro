# AI Orchestration Boundary Enforcement Skill

1. **Skill Name**
- `ai-orchestration-boundary-enforcement`

2. **Purpose**
Ensure orchestration behavior remains reliable, safe, and bounded by clearly separated responsibilities across agents, deterministic tools, and FastAPI modules.

3. **Scope**
In-scope items:
- Domain routing and context assembly workflow.
- Safety gate ordering before mutable paths.
- Strict validation and streaming of typed actions and diffs.
- Error handling and determinism requirements for tool invocation.

Out-of-scope items:
- Vendor-specific prompt tuning lock-in.
- Embedding domain formulas inside prompts.

4. **Inputs & Preconditions**
Required inputs:
- `agents/AI_ORCHESTRATION.md`
- `agents/CONTRACTS.md`
- `agents/SAFETY.md`
- Tool schemas and domain module interfaces.

Assumptions:
- Domain is one of `nutrition`, `fitness`, `health`.
- Tool contracts are modeled as strict typed schemas.

Constraints:
- Orchestrator cannot own persistence/auth or direct mutations.
- Unsafe contexts must enforce restricted or refusal mode.

5. **Definitions**
- `Orchestrator`: Layer responsible for context assembly, retrieval, tool invocation, and stream composition.
- `Deterministic tool`: Function that yields stable structured output for identical inputs.
- `Leakage prevention`: Guardrail preventing source-of-truth math/state mutation from moving into prompts/orchestrator.

6. **Principles & Policies (Normative)**
- MUST keep deterministic numeric/program logic in tools. Source: `agents/AI_ORCHESTRATION.md#Key decisions`
- MUST keep persistence, auth, and transactions in FastAPI modules. Source: `agents/AI_ORCHESTRATION.md#Key decisions`
- MUST validate typed actions before streaming final action payload. Source: `agents/AI_ORCHESTRATION.md#Key decisions`
- MUST run safety classification before mutable tool paths. Source: `agents/AI_ORCHESTRATION.md#Orchestration sequence`
- MUST NOT apply actions directly from orchestrator. Source: `agents/AI_ORCHESTRATION.md#Leakage prevention rules`
- SHOULD keep tool behavior deterministic for same inputs; non-deterministic runs must emit provenance fields. Source: `agents/AI_ORCHESTRATION.md#Determinism and error handling`

Conflicts:
- No direct conflict; residual ambiguity is whether router is deterministic or model-routed for mixed-domain requests.

7. **Standard Operating Procedure (SOP)**
1. Validate request auth/domain/ownership context.
2. Assemble profile + current plan context and run safety classifier.
3. If safe, retrieve domain RAG evidence and invoke domain agent with tool schemas.
4. Validate `proposed_actions` against strict schemas.
5. Perform backend dry-run to compute deterministic `plan_diff` preview.
6. Stream ordered events and persist conversation/tool-call logs; stop on schema/safety violations.

Fast path:
- Single-domain request with existing plan and no safety flags.
- Run standard sequence without rerouting and emit one action/diff payload set.

Full compliance path:
- Ambiguous domain, safety flags, or tool failures.
- Add restricted mode handling, structured error stream, and explicit no-mutation behavior.

8. **Checklists**
Pre-flight checklist:
- [ ] Domain routing strategy selected and justified.
- [ ] Safety gate placement verified before mutable operations.

Execution checklist:
- [ ] Tool calls and outputs are schema-validated.
- [ ] Orchestrator performs no direct mutation.

Review checklist:
- [ ] Diff preview generated for mutable proposals.
- [ ] Failure paths return structured errors and preserve state.

Release/Completion checklist:
- [ ] Golden conversation tests updated for orchestration changes.
- [ ] Logging captures tool success/failure and safety mode transitions.

9. **Deliverables & Artifacts**
- Orchestration behavior summary (sequence, routing, safety mode outcomes).
- Updated schema/test artifacts for action validation and stream ordering.
- Audit-ready evidence: tool call logs and safety gating test output.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Orchestration sequence|Leakage prevention rules|Determinism" agents/AI_ORCHESTRATION.md`
- `rg -n "MUST never apply actions directly" agents/AI_ORCHESTRATION.md`
- `rg -n "ai-orchestration-boundary-enforcement" agents/skills/AI_ORCHESTRATION.skill.md`

Pass criteria:
- Sequence includes safety -> retrieval -> tools -> schema validation -> diff preview -> stream.
- No path mutates state outside apply module transaction.

Fail criteria:
- Action schemas are weakly validated or unknown fields accepted.
- Unsafe messages still produce mutable action proposals.

11. **Failure Modes & Recovery**
- Failure mode: Orchestrator emits actions without strict validation.
  Detection: malformed action payload reaches frontend.
  Recovery: enforce discriminated union validation and reject invalid payloads.
- Failure mode: Tool error partially mutates state.
  Detection: state change appears after tool failure.
  Recovery: isolate mutation to apply endpoint transactions and rollback on error.

12. **Security, Privacy, Compliance**
- Applicable requirements: safe gating, no unauthorized mutation, minimal sensitive logging.
- Enforcement in this skill: mandates pre-mutation safety checks and module-boundary separation.
- Never do:
  - Bypass safety classifier for performance shortcuts.
  - Embed persistent business rules directly in prompt text.

13. **Examples**
Happy path:
1. User requests exercise substitution.
2. Orchestrator runs safety, retrieves fitness chunks, invokes `SwapExercise`, validates action, computes diff.
3. Stream includes citations/actions/diff and waits for apply confirmation.

Edge case:
1. User request triggers high-risk safety category.
2. Orchestrator enters refusal mode and omits mutable actions.
3. Stream contains `safety_flags` and refusal response only.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/AI_ORCHESTRATION.md`.
