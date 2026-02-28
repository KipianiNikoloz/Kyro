# Curated RAG Operations Skill

1. **Skill Name**
- `curated-rag-operations`

2. **Purpose**
Run a safe, deterministic retrieval pipeline grounded in curated in-repo content so responses are evidence-backed and citation-faithful.

3. **Scope**
In-scope items:
- Curated content location and metadata requirements.
- Ingestion and indexing pipeline quality gates.
- Runtime retrieval behavior and citation policy.
- Protected reindex operations and audit expectations.

Out-of-scope items:
- Arbitrary web crawling/ingestion in MVP.
- Automated external knowledge synchronization.

4. **Inputs & Preconditions**
Required inputs:
- `agents/RAG.md`
- Curated content directories under `content/`.
- RAG storage tables (`rag_doc`, `rag_chunk`) and indexing pipeline.

Assumptions:
- Documents include required metadata header fields.
- Retrieval context includes message, profile summary, and current plan summary.

Constraints:
- Ingestion must reject non-curated sources and invalid metadata.
- Citations must map to stored curated chunks only.

5. **Definitions**
- `Curated source`: Approved markdown content under designated repo paths.
- `Chunk anchor`: Heading-derived pointer used for citation rendering.
- `Citation fidelity`: Guarantee that cited records correspond to real stored chunks.

6. **Principles & Policies (Normative)**
- MUST ingest curated in-repo markdown sources only. Source: `agents/RAG.md#Key decisions`
- MUST require metadata headers (`doc_id`, `domain`, `version`, `last_updated`). Source: `agents/RAG.md#Curated content paths`
- MUST validate metadata/domain and reject empty chunks during ingestion. Source: `agents/RAG.md#Ingestion pipeline`
- MUST preserve deterministic chunk order and source anchors. Source: `agents/RAG.md#Ingestion quality gates`
- MUST retrieve with domain filter and context-aware query components. Source: `agents/RAG.md#Retrieval pipeline`
- MUST NOT fabricate citations; citations must map to stored curated sources. Source: `agents/RAG.md#Citation policy`

Conflicts:
- No direct conflict; ambiguity exists on default `k` tuning and reranking thresholds per domain.

7. **Standard Operating Procedure (SOP)**
1. Scan only approved `content/{nutrition,fitness,health,policy}` directories.
2. Validate metadata headers and domain values before chunking.
3. Chunk deterministically by heading/window, embed, and upsert with metadata/anchors.
4. At runtime, build query from message + profile constraints + current plan summary.
5. Retrieve domain-filtered top-k chunks and return citation metadata to agent.
6. Stop if metadata invalid, source unapproved, or citation mapping cannot be guaranteed.

Fast path:
- Add/update curated document with valid metadata.
- Reindex affected docs and run citation mapping validation.

Full compliance path:
- Retrieval strategy or citation schema changes.
- Update contracts/tests/observability and verify backward compatibility.

8. **Checklists**
Pre-flight checklist:
- [ ] Content path is approved curated directory.
- [ ] Metadata header completeness validated.

Execution checklist:
- [ ] Chunking and upsert preserve deterministic order and anchors.
- [ ] Retrieval applies domain filter and context inputs.

Review checklist:
- [ ] Citations resolve to stored chunk records.
- [ ] No fabricated or orphaned citation references.

Release/Completion checklist:
- [ ] Reindex endpoint remains protected and auditable.
- [ ] RAG regression tests pass for retrieval and citation mapping.

9. **Deliverables & Artifacts**
- Updated curated content files with compliant metadata headers.
- Ingestion/retrieval test evidence including chunk and citation mapping checks.
- Reindex operation logs with actor/timestamp.

10. **Quality Gates & Verification**
Verification steps:
- `rg -n "Curated content paths|Required doc header metadata|Citation policy" agents/RAG.md`
- `rg -n "MUST ingest curated docs only|fabricated citations are forbidden" agents/RAG.md`
- `rg -n "curated-rag-operations" agents/skills/RAG.skill.md`

Pass criteria:
- Every ingested doc is curated, metadata-complete, and citation-resolvable.
- Retrieval returns domain-filtered evidence and conservative fallback when no evidence exists.

Fail criteria:
- Pipeline indexes non-curated content.
- Assistant emits citations not present in `rag_doc`/`rag_chunk` records.

11. **Failure Modes & Recovery**
- Failure mode: missing metadata header in new content file.
  Detection: ingestion rejects file or indexing silently skips it.
  Recovery: add required metadata fields and rerun ingestion.
- Failure mode: citation anchor drift after heading edit.
  Detection: frontend citation links fail or mismatch chunk IDs.
  Recovery: reindex document, regenerate anchors, rerun citation tests.

12. **Security, Privacy, Compliance**
- Applicable requirements: curated-only ingestion, protected reindex endpoint, audit logs.
- Enforcement in this skill: strict path/metadata validation and no-fabrication citation rule.
- Never do:
  - Ingest arbitrary internet content in MVP.
  - Emit citations without stored-source provenance.

13. **Examples**
Happy path:
1. Add updated nutrition guideline markdown with valid metadata.
2. Pipeline chunks and indexes content with anchors.
3. Retrieval returns relevant chunk and frontend renders citation correctly.

Edge case:
1. User asks question outside curated evidence set.
2. Retrieval returns no relevant chunks.
3. Assistant responds conservatively without fabricated citation.

14. **Change Log**
- `2026-02-11`: `v1.0.0` - Initial version. Derived from `agents/RAG.md`.
