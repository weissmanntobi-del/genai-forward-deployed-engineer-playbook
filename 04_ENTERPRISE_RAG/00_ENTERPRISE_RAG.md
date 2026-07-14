# Enterprise Retrieval-Augmented Generation Engineering

> **Classification:** Required  
> **Target:** All levels

## RAG is a data and authorization system before it is a prompt

A production RAG system is responsible for acquiring evidence, preserving ownership and permissions, selecting relevant context, producing a grounded response, and proving how the response was produced. Most failures cannot be fixed by rewriting the prompt. Treat ingestion, retrieval, authorization, generation, and presentation as separate failure domains with separate metrics.

## 1. Define the knowledge contract

For each source, record:

- Business owner and technical owner.
- Source-of-truth status.
- Document types, languages, and expected volume.
- Update and deletion events.
- Permission model and how entitlements are obtained.
- Retention and legal constraints.
- Parsing limitations.
- Expected freshness.
- Conflict-resolution policy when sources disagree.

Do not ingest a source merely because it is available. A stale or ownerless source can increase confidence while reducing correctness.

## 2. Build a reliable ingestion pipeline

A robust pipeline normally performs:

1. Source extraction with a checkpoint or cursor.
2. File validation, malware/content scanning where required, and format detection.
3. Parsing and structural extraction.
4. Normalization while preserving headings, tables, lists, and page references.
5. Deduplication and canonical-document identification.
6. Metadata and ACL validation.
7. Chunking.
8. Embedding and index write.
9. Quality checks and publication.
10. Lineage recording and metrics.

Use idempotent document and chunk identifiers. Keep the canonical source separate from the derived index. Support reprocessing when the parser, chunker, embedding model, or metadata schema changes. A new index version should be built and validated before traffic is switched.

## 3. Chunking is a retrieval decision

Chunk size affects recall, precision, context completeness, and cost. Fixed token windows are easy but may split a policy exception from its condition. Structure-aware chunking uses headings, sections, table rows, or semantic boundaries. Parent-child retrieval can use small chunks for matching and larger parent sections for context.

Evaluate chunking using labeled queries. Compare:

- Evidence recall at k.
- Percentage of retrieved chunks that contain the complete answer evidence.
- Redundancy and duplicated context.
- Token usage.
- Permission correctness.
- Citation usability.

Avoid tuning chunk size from intuition alone.

## 4. Embeddings, lexical retrieval, and hybrid search

Dense embeddings capture semantic similarity but can miss exact identifiers, error codes, product names, and rare terms. Lexical search handles exact matches but can miss paraphrases. Hybrid retrieval often provides a stronger baseline. A reranker can improve ordering after a broader first-stage retrieval.

Version the embedding model and record it with the index. Normalize vectors when the similarity function requires it. Cache embeddings for deterministic content. When changing models, run a backfill into a new index rather than mixing incompatible vectors.

## 5. Authorization must happen before evidence reaches the model

The model must never receive evidence the user is not allowed to read. Enforce access in the retrieval layer with trusted claims and source-derived entitlements. Do not ask the model to ignore unauthorized text.

Design for:

- User, group, role, region, tenant, case, and purpose-based access.
- Deny-by-default behavior when ACL metadata is missing.
- Negative authorization tests.
- Entitlement changes and deletion propagation.
- Cache partitioning by authorization scope.
- Auditable policy decisions.

For multi-tenant systems, test that identical queries from different tenants return different authorized evidence. Include malicious attempts to name another tenant’s document.

## 6. Query understanding

A user query may require normalization, acronym expansion, language detection, conversation-state resolution, or decomposition. Query rewriting should not broaden access or silently change intent. Preserve the original query for audit and evaluation.

Use decomposition carefully. A complex question might require separate retrieval for policy, product status, and incident history. Aggregate only after each evidence set has been authorized and scored.

## 7. Retrieval pipeline

A practical pipeline can include:

1. Policy check and tenant scope.
2. Query rewrite or expansion.
3. Hybrid candidate retrieval.
4. Metadata and authorization filters.
5. Reranking.
6. Diversity or redundancy control.
7. Evidence sufficiency check.
8. Context assembly.

Record why each chunk was selected. Set a minimum evidence threshold and abstain when the answer cannot be supported. More context is not always better; irrelevant context increases cost and can distract the model.

## 8. Context construction and grounding

The generation prompt should clearly distinguish instructions from evidence. Treat retrieved text as untrusted data because documents can contain adversarial instructions. Use source delimiters, chunk identifiers, and an explicit rule that evidence cannot override application policy.

Request a structured response containing answer, citations, uncertainty, and escalation reason when applicable. Validate that cited chunk identifiers exist and that claims map to evidence. A citation is not proof of grounding if the cited source does not support the statement.

## 9. Conflicts, freshness, and abstention

Define behavior for:

- Two sources with conflicting policy.
- A source past its freshness SLO.
- A document whose owner or ACL cannot be resolved.
- No relevant evidence.
- Evidence below a confidence threshold.

A strong system may answer: “The currently authorized sources conflict. Policy version 12 says X, while regional addendum 4 says Y. I cannot determine which governs this case; escalate to the policy owner.” That is more trustworthy than selecting one source silently.

## 10. Evaluation by failure domain

### Ingestion evaluation

Measure parse success, table fidelity, metadata completeness, ACL completeness, duplication, and freshness.

### Retrieval evaluation

Use recall@k, precision@k, mean reciprocal rank, evidence completeness, and authorization correctness. Segment by query type, language, source, and risk.

### Generation evaluation

Measure claim groundedness, citation correctness, answer completeness, abstention quality, clarity, and instruction adherence.

### End-to-end evaluation

Measure task success, user acceptance, handling time, escalation quality, policy leakage, latency, and cost. Include adversarial and negative cases.

A common debugging sequence is: verify source existence, parser output, metadata, ACL decision, candidate retrieval, reranking, context, and only then generation.

## 11. Index lifecycle and operations

Treat the index as a versioned release artifact. Support:

- Blue/green index builds.
- Backfill and delta synchronization.
- Freshness monitoring.
- Failed-document quarantine.
- Deletion and entitlement-change propagation.
- Rollback to a known-good index.
- Capacity and latency monitoring.
- Disaster recovery and rebuild estimates.

Define an owner for source-quality incidents. A model team cannot fix a broken upstream contract alone.

## 12. Cost and latency

Break latency into query understanding, retrieval, reranking, generation, and post-processing. Use parallelism only where correctness permits it. Cache public or stable results carefully; never share permission-sensitive cache entries across scopes.

Cost includes embeddings, index operations, reranking, model tokens, storage, re-indexing, observability, and human review. Reduce context by improving retrieval before simply choosing a smaller model.

## 13. Worked design example

For an enterprise support copilot:

- Ingest policy and product sources with document owners and group ACLs.
- Reject documents without valid entitlements.
- Create structure-aware chunks with page and section lineage.
- Use hybrid retrieval, group filters, and a reranker.
- Require at least two supporting chunks for high-risk policy answers.
- Produce sentence-level citations.
- Abstain on conflicts or stale evidence.
- Collect feedback reasons such as missing source, wrong region, stale policy, incomplete answer, or access problem.
- Monitor retrieval recall, citation correctness, ACL leakage, freshness, latency, cost, and accepted-answer rate.
- Roll out by product and region with an index rollback path.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** retrieves first and removes unauthorized chunks after generation; caches across tenants; or treats a system prompt as an access-control mechanism.

**Weak:** says “chunk, embed, store in vector database, retrieve top k.”

**Acceptable:** adds metadata filters, citations, evaluation, and abstention.

**Strong:** defines source contracts, hybrid retrieval, negative authorization tests, index lifecycle, failure-domain metrics, and rollout.

**Exceptional:** diagnoses likely failure before proposing tuning, handles source conflict and deletion, quantifies retrieval trade-offs, and explains how evidence quality affects customer workflow and liability.

## Practical exercise

Create twenty labeled queries spanning exact identifiers, paraphrases, multi-hop questions, conflicting policy, missing evidence, unauthorized content, stale content, and multilingual requests. Compare two chunking strategies and lexical, dense, and hybrid retrieval. Produce an error analysis that recommends one change and states what regression it might create.
