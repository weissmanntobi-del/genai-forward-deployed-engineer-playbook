# RAG Debugging Playbook

> **Classification:** Required  
> **Target:** FDE II–IV

## Diagnose in dependency order

1. Confirm the expected source exists and is current.
2. Inspect parser output and structural fidelity.
3. Validate document and chunk metadata.
4. Reproduce the authorization decision for the user.
5. Inspect first-stage candidates and scores.
6. Inspect reranker ordering and diversity.
7. Verify context assembly and truncation.
8. Check generated claims and citations.
9. Compare the failure against labeled evaluation slices.

## Failure signatures

- **No source retrieved:** ingestion, metadata, vocabulary mismatch, or ACL denial.
- **Wrong source ranked first:** hybrid weights, chunk quality, reranker, or stale duplicate.
- **Correct source but wrong answer:** incomplete chunk, context conflict, prompt, or model behavior.
- **Correct answer with wrong citation:** citation binding or post-processing defect.
- **Leakage:** authorization, cache partitioning, metadata default, or test gap; treat as an incident.
- **Latency spike:** candidate count, reranking, context size, model call, or downstream saturation.

## Required incident evidence

Record query, user authorization scope, source/index versions, candidate chunks before and after filters, reranker scores, context sent, model/prompt version, response, citations, latency spans, and trace ID. Redact sensitive content according to policy.

## Remediation discipline

Change one failure domain at a time. Add a regression case before release. State the likely trade-off: increasing candidate count may improve recall but increase latency and irrelevant context; stricter evidence thresholds may improve trust but increase abstention.
