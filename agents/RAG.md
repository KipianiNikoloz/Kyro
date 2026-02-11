# RAG: Curated Content Ingestion and Retrieval
Version: 1.0.0
Last Updated: 2026-02-10
Owner Role: `rag_agent`

## Purpose
Define a safe, deterministic RAG pipeline grounded on curated repository content.

## Scope
- Curated content format.
- Ingestion/indexing pipeline.
- Runtime retrieval and citation policy.
- Reindex operational controls.

## Non-goals
- Arbitrary web crawling/ingestion in MVP.
- Fully automated internet knowledge sync.

## Key decisions
- RAG sources are curated markdown files in-repo only.
- Metadata headers are mandatory.
- Retrieval is domain-filtered and context-aware.
- Non-trivial guidance SHOULD include citations when relevant chunks exist.

## Curated content paths
- `content/nutrition/*.md`
- `content/fitness/*.md`
- `content/health/*.md`
- `content/policy/*.md`

Required doc header metadata:
- `doc_id`
- `domain`
- `version`
- `last_updated`
- optional `tags`

Example header:
```markdown
---
doc_id: nutrition.calorie-deficit-basics
domain: nutrition
version: 1.2.0
last_updated: 2026-01-20
tags: [weight-loss, adherence]
---
# Calorie Deficit Basics
```

## Ingestion pipeline
1. Scan approved curated directories.
2. Validate metadata and domain.
3. Chunk content by heading/window (~300-800 tokens, overlap ~80-120).
4. Embed and upsert into `rag_doc` and `rag_chunk`.
5. Persist metadata (domain, tags, source path, heading anchors, chunk index).
6. Record `last_indexed_at`.
7. Emit ingestion logs and quality counters.

Ingestion quality gates:
- Reject missing metadata.
- Reject empty chunks.
- Preserve deterministic chunk order.
- Preserve source path + heading anchors for citation rendering.

## Retrieval pipeline
Query context MUST include:
- user message
- profile constraints summary
- current domain plan summary

Retrieval behavior:
- filter by domain
- retrieve top-k chunks (`k ~ 8` default)
- optional rerank later
- return chunks + citation metadata to agent

Citation object example:
```json
{
  "doc_id": "nutrition.calorie-deficit-basics",
  "chunk_id": "chunk_003",
  "domain": "nutrition",
  "title": "Calorie Deficit Basics",
  "version": "1.2.0",
  "source_path": "content/nutrition/calorie-deficit-basics.md",
  "heading": "Setting a Safe Deficit",
  "anchor": "#setting-a-safe-deficit"
}
```

## Citation policy
- Non-trivial guidance SHOULD cite >=1 chunk when retrieval has relevant evidence.
- If no relevant chunks are found, assistant SHOULD respond conservatively.
- Citations MUST map to stored curated sources; fabricated citations are forbidden.

## Reindex endpoint
- `POST /rag/reindex`
- Must be protected and auditable.
- Must log actor and timestamp.

## Checklists
- [ ] New docs include required metadata header.
- [ ] Ingestion validates metadata/domain and stores anchors.
- [ ] Retrieval combines message + profile + plan context.
- [ ] Citations render reliably in frontend.
- [ ] Reindex endpoint is protected and logged.

## Examples
- Example retrieval input:
```json
{
  "domain": "fitness",
  "user_message": "I only have dumbbells for 4 weeks, can we progress safely?",
  "profile_constraints_summary": "novice, mild knee pain, 45 min sessions",
  "current_plan_summary": "4-day split with barbell emphasis"
}
```

## Related docs
- [`ARCHITECTURE.md`](./ARCHITECTURE.md)
- [`AI_ORCHESTRATION.md`](./AI_ORCHESTRATION.md)
- [`CONTRACTS.md`](./CONTRACTS.md)
- [`SECURITY.md`](./SECURITY.md)
- [`SAFETY.md`](./SAFETY.md)
