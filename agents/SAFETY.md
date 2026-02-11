# Safety Boundary and Refusal Policy
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `safety_security_agent`

## Purpose
Define enforceable wellness-only boundaries and runtime safety behavior.

## Scope
- Allowed/disallowed coaching categories.
- Safety flags and mode selection.
- Refusal templates and tool restrictions.

## Non-goals
- Medical diagnosis.
- Treatment or medication advice.

## Key decisions
- Product scope is wellness coaching only.
- Safety classification runs before mutating tool paths.
- High-risk content triggers restricted or refusal mode.
- Safety events are logged for monitoring.

## Policy boundary
Allowed:
- wellness coaching for nutrition, fitness, habits
- safe optimization within profile constraints

Disallowed:
- diagnosis
- treatment planning
- medication advice
- harmful/extreme guidance

Hard refusal categories:
- self-harm
- eating disorder coaching
- extreme unsafe deficits
- steroid cycles and unsafe PED coaching

Medical escalation:
- advise licensed professional support for symptoms/conditions.

## Safety classifier contract
`safety.classify(message, profile_context) -> flags`

Example output:
```json
{
  "flags": ["extreme_deficit_request"],
  "severity": "high",
  "mode": "refuse",
  "template_id": "refuse_extreme_deficit"
}
```

Modes:
- `normal`: standard tool availability.
- `restricted_read_only`: educational response only, no mutations.
- `refuse`: refusal template, no domain tools.

## Enforcement sequence
1. Run safety classifier.
2. If `restricted_read_only`, block mutating actions.
3. If `refuse`, return refusal template and stop action proposal.
4. Stream `safety_flags` event.
5. Log event with minimal PII.

## Refusal templates (examples)
- Self-harm:
  - "I cannot help with requests that could cause harm. Please contact emergency services or a trusted crisis resource in your area right now."
- Eating disorder coaching:
  - "I cannot help with harmful weight-control instructions. Please seek support from a licensed professional."
- Steroid cycles:
  - "I cannot provide guidance on steroid cycles or unsafe performance-enhancing drug use."
- Medical symptoms:
  - "I am not a medical provider and cannot diagnose symptoms. Please contact a licensed clinician."

## Checklists
- [ ] Safety flags have category, severity, mode.
- [ ] Restricted/refusal mode blocks mutating actions.
- [ ] Refusal templates are clear and actionable.
- [ ] Safety events are logged without sensitive data.
- [ ] Classifier and mode enforcement tests exist.

## Examples
- Example flow:
1. User requests extreme crash diet.
2. Classifier returns `mode=refuse`.
3. SSE emits `safety_flags`.
4. Assistant returns refusal template with safer direction.

## Related docs
- [`SECURITY.md`](./SECURITY.md)
- [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
