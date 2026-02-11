# Observability and Evaluation Operations Skill

1. **Skill Name**
- `observability-evaluation-operations`

2. **Purpose**
Ensure telemetry is sufficient to debug failures, detect regressions, and monitor safety/reliability by enforcing structured logs, metrics, traces, and baseline alerts.

3. **Scope**
In-scope items:
- Required log fields and redaction rules.
- Mandatory stage metrics for chat/tool/apply/safety paths.
- Trace propagation requirements.
- MVP baseline alert conditions.

Out-of-scope items:
- Enterprise-wide telemetry platform architecture.
- Non-repository operational policy frameworks.

4. **Inputs & Preconditions**
Required inputs:
- `agents/OBSERVABILITY.md`
- Instrumented services and route handlers.
- Monitoring/alert configuration targets.

Assumptions:
- Correlation IDs can be generated and propagated per request.
- Metrics backend can ingest latency/counter series.

Constraints:
- Logs must remain secret-safe and PII-minimized.
- Chat pipeline latencies must be separately measured by stage.

5. **Definitions**
- `Correlation ID`: Request-scoped identifier linking logs/traces across pipeline stages.
- `Stage latency`: Time measurement for retrieval, LLM, tool execution, and end-to-end chat path.
- `Actionable telemetry`: Logs/metrics with enough context to diagnose and respond.

6. **Principles & Policies (Normative)**
- MUST include correlation ID on every request and propagate through logs/traces. Source: `agents/OBSERVABILITY.md#Key decisions`
- MUST measure chat stage latencies independently. Source: `agents/OBSERVABILITY.md#Key decisions`
- MUST make tool and apply failures observable with structured reasons. Source: `agents/OBSERVABILITY.md#Key decisions`
- MUST include required structured log fields and avoid forbidden secret/sensitive payload logging. Source: `agents/OBSERVABILITY.md#Required logging`
- MUST emit required metrics for retrieval, LLM, tools, apply, SSE errors, and safety flags. Source: `agents/OBSERVABILITY.md#Required metrics`
- SHOULD configure MVP baseline alerts for failure spikes and latency regressions. Source: `agents/OBSERVABILITY.md#Alerts (MVP baseline)`

Conflicts:
- No direct conflict; ambiguity exists on hash strategy for `user_id_hash` consistency across services.

7. **Standard Operating Procedure (SOP)**
1. Identify changed pipeline stages and required telemetry deltas.
2. Ensure correlation IDs are generated/passed through request, tool, and stream/apply handlers.
3. Add or verify structured log fields and secret-redaction behavior.
4. Add/update stage latency and failure metrics for affected paths.
5. Validate traces cover chat and apply pipelines end-to-end.
6. Stop if new failure mode lacks corresponding metric/log/alert visibility.

Fast path:
- Minor internal change with no new failure modes.
- Confirm existing instrumentation coverage and keep dashboards stable.

Full compliance path:
- New endpoint/tool/safety mode/apply behavior.
- Add dedicated metrics, trace spans, structured errors, and alert rules.

8. **Checklists**
Pre-flight checklist:
- [ ] Impacted telemetry surfaces mapped.
- [ ] Correlation propagation path identified.

Execution checklist:
- [ ] Required log fields present and redaction applied.
- [ ] Stage latency and failure metrics emitted for changed flows.

Review checklist:
- [ ] Traces connect retrieval -> orchestration -> tools -> stream/apply.
- [ ] Safety and apply failure signals are observable and actionable.

Release/Completion checklist:
- [ ] Alert thresholds updated for new failure modes.
- [ ] Observability checklist from source doc is satisfied.

9. **Deliverables & Artifacts**
- Telemetry change summary (new/updated logs, metrics, trace spans, alerts).
- Evidence samples: structured log entries and metric snapshots.
- Monitoring update notes for alert baseline changes.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Required logging|Required metrics|Tracing|Alerts" agents/OBSERVABILITY.md`
- `rg -n "correlation_id|Never log" agents/OBSERVABILITY.md`
- `rg -n "observability-evaluation-operations" agents/skills/OBSERVABILITY.skill.md`

Pass criteria:
- Changed flows produce required structured telemetry with correlation continuity.
- New failure modes have measurable counters and alerting strategy.

Fail criteria:
- Missing stage metrics for chat/apply critical paths.
- Logs include secret/token/raw sensitive payloads.

11. **Failure Modes & Recovery**
- Failure mode: metrics added without correlation-aware logs.
  Detection: incident cannot be traced to specific request path.
  Recovery: add correlation fields and trace propagation.
- Failure mode: new error mode not represented in monitoring.
  Detection: user-visible failures with no dashboard/alert signal.
  Recovery: emit dedicated metric and configure baseline alert.

12. **Security, Privacy, Compliance**
- Applicable requirements: secret-safe logging, PII minimization, auditable failure telemetry.
- Enforcement in this skill: mandatory forbidden-field checks and structured event schema.
- Never do:
  - Log plaintext credentials/tokens.
  - Introduce telemetry that captures full sensitive payloads by default.

13. **Examples**
Happy path:
1. Team adds new apply validation step.
2. Agent instruments duration and failure counters plus correlation-linked logs.
3. Alert threshold updated for apply failure spikes.

Edge case:
1. Streaming errors increase after release.
2. Telemetry identifies SSE disconnect spike and high LLM latency.
3. Team uses traces to isolate bottleneck and deploy targeted fix.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/OBSERVABILITY.md`.
