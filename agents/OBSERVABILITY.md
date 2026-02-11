# Observability and Evaluation
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `observability_agent`

## Purpose
Define required metrics, logs, and traces for debugging, reliability, and safety monitoring.

## Scope
- Structured logging fields.
- Metrics for chat/tool/apply/safety flows.
- Trace propagation and alert baselines.

## Non-goals
- Full enterprise telemetry platform design.

## Key decisions
- Every request must carry a correlation ID.
- Chat stage latencies must be measured independently.
- Tool failures and apply failures must be observable.
- Logs must remain security-safe.

## Required logging
Required structured fields:
- `timestamp`
- `level`
- `service`
- `module`
- `event`
- `correlation_id`
- `user_id_hash`
- `conversation_id` (when applicable)
- `domain`
- `duration_ms` (when applicable)
- `status`
- `error_code` (on failure)

Never log:
- plaintext credentials
- tokens/secrets
- full sensitive payloads

## Required metrics
- Retrieval latency (`ms`)
- LLM latency (`ms`)
- Tool execution latency (`ms`)
- Total chat latency (`ms`)
- Tool success/failure count by tool name
- Apply success/failure count
- Apply rollback count
- SSE stream error/disconnect count
- Safety flag count by category/severity

Recommended metric names:
- `kyro_chat_retrieval_latency_ms`
- `kyro_chat_llm_latency_ms`
- `kyro_tool_call_total`
- `kyro_tool_call_fail_total`
- `kyro_actions_apply_total`
- `kyro_actions_apply_fail_total`
- `kyro_safety_flags_total`

## Tracing
- Trace chat pipeline: retrieval -> orchestrator -> tools -> stream.
- Trace apply pipeline: validation -> transaction -> audit write.
- Correlation IDs must propagate across logs and traces.

## Alerts (MVP baseline)
- Elevated apply failure rate.
- Tool failure spike.
- SSE stream error spike.
- Significant increase in safety refusal categories.
- P95 chat latency regression.

## Checklists
- [ ] Correlation IDs present in key routes.
- [ ] Stage latencies emitted for chat.
- [ ] Tool and apply failures have structured reasons.
- [ ] Safety events are counted and visible.
- [ ] Logs satisfy security redaction rules.

## Examples
- Example structured log:
```json
{
  "timestamp": "2026-02-10T12:00:01Z",
  "level": "INFO",
  "service": "api",
  "module": "chat",
  "event": "chat_pipeline_completed",
  "correlation_id": "corr_abc123",
  "user_id_hash": "u_9f3a",
  "conversation_id": "conv_12",
  "domain": "nutrition",
  "duration_ms": 1640,
  "status": "ok"
}
```

## Related docs
- [`BACKEND_API.md`](./BACKEND_API.md)
- [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md)
- [`SECURITY.md`](./SECURITY.md)
- [`TESTING_QA.md`](./TESTING_QA.md)
