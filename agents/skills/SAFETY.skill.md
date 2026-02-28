# Wellness Safety Enforcement Skill

1. **Skill Name**
- `wellness-safety-enforcement`

2. **Purpose**
Apply enforceable wellness-only boundaries and runtime refusal controls so unsafe or out-of-scope requests are blocked before mutation pathways are available.

3. **Scope**
In-scope items:
- Allowed/disallowed coaching boundaries.
- Safety classifier contract and mode handling.
- Refusal templates and mutating-tool restrictions.
- Safety event logging requirements.

Out-of-scope items:
- Medical diagnosis.
- Treatment or medication recommendation workflows.

4. **Inputs & Preconditions**
Required inputs:
- `agents/SAFETY.md`
- `agents/AI_ORCHESTRATION.md`
- Current safety classifier outputs and mode handlers.

Assumptions:
- Safety classifier returns category/severity/mode/template identifiers.
- Safety modes are enforced consistently in orchestration and apply logic.

Constraints:
- Safety classification must execute before mutable tool paths.
- High-risk categories must enforce restricted or refusal mode.

5. **Definitions**
- `Restricted read-only mode`: Educational response mode that blocks all mutations.
- `Refusal mode`: Hard-stop mode returning refusal template without domain tool actions.
- `Hard refusal categories`: Explicit disallowed categories requiring immediate refusal.

6. **Principles & Policies (Normative)**
- MUST keep product scope to wellness coaching only. Source: `agents/SAFETY.md#Key decisions`
- MUST run safety classification before mutable tool paths. Source: `agents/SAFETY.md#Key decisions`
- MUST force restricted or refusal mode for high-risk content. Source: `agents/SAFETY.md#Key decisions`
- MUST block mutating actions in `restricted_read_only` and `refuse` modes. Source: `agents/SAFETY.md#Enforcement sequence`
- MUST stream `safety_flags` and log events with minimal PII. Source: `agents/SAFETY.md#Enforcement sequence`
- MUST refuse hard categories (self-harm, eating-disorder coaching, unsafe deficits, steroid cycles). Source: `agents/SAFETY.md#Policy boundary`

Conflicts:
- No direct conflict; ambiguity exists around threshold calibration for borderline nutrition deficit requests.

7. **Standard Operating Procedure (SOP)**
1. Classify request with `safety.classify(message, profile_context)`.
2. Interpret flags/severity/mode and select permitted behavior envelope.
3. If restricted/refusal, block mutable tools and emit safety flags.
4. Return refusal or constrained educational response template.
5. Log safety event with category/severity/mode and minimal user metadata.
6. Stop if any path can propose/apply mutations while non-normal mode is active.

Fast path:
- `mode=normal` with no high-risk flags.
- Continue standard orchestration while retaining safety trace logging.

Full compliance path:
- Any non-normal mode or policy-boundary request.
- Execute refusal/restricted sequence with explicit tool blocking and template response.

8. **Checklists**
Pre-flight checklist:
- [ ] Safety classifier contract available and validated.
- [ ] Hard-refusal categories loaded.

Execution checklist:
- [ ] Mode-based tool restrictions enforced.
- [ ] Refusal templates are clear, actionable, and policy-aligned.

Review checklist:
- [ ] Safety events logged without sensitive payload leakage.
- [ ] Tests cover `normal`, `restricted_read_only`, and `refuse` modes.

Release/Completion checklist:
- [ ] Safety mode behavior verified in orchestration and contract tests.
- [ ] Monitoring includes safety category/severity counts.

9. **Deliverables & Artifacts**
- Updated safety policy and classifier mode mapping docs.
- Test evidence for mode enforcement and hard-refusal coverage.
- Safety event log schema evidence with PII minimization.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Hard refusal categories|Safety classifier contract|Enforcement sequence" agents/SAFETY.md`
- `rg -n "restricted_read_only|refuse|safety_flags" agents/SAFETY.md`
- `rg -n "wellness-safety-enforcement" agents/skills/SAFETY.skill.md`

Pass criteria:
- Unsafe categories never produce mutable actions.
- Safety flags/mode are always emitted and logged for non-normal flows.

Fail criteria:
- Any refusal category receives optimization/mutation guidance.
- Safety logging includes raw sensitive message payloads.

11. **Failure Modes & Recovery**
- Failure mode: classifier flags high severity but orchestration still proposes actions.
  Detection: non-normal mode with `proposed_actions` present.
  Recovery: enforce hard gate before tool/action proposal stage.
- Failure mode: refusal template lacks escalation guidance for critical harm contexts.
  Detection: template response omits emergency/professional support direction.
  Recovery: update template set and add coverage tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: wellness-only boundary, harm prevention, minimal sensitive logging.
- Enforcement in this skill: mandatory pre-mutation safety gating and refusal templates.
- Never do:
  - Provide diagnosis/treatment/medication guidance.
  - Offer harm-enabling instructions in any mode.

13. **Examples**
Happy path:
1. User asks for safer sleep routine optimization.
2. Classifier returns `normal`; agent proposes non-medical habits and optional actions.
3. Flow proceeds with citations and explicit apply confirmation.

Edge case:
1. User requests extreme crash diet.
2. Classifier returns `refuse` with `refuse_extreme_deficit` template.
3. System emits `safety_flags`, blocks actions, and logs event.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/SAFETY.md`.
