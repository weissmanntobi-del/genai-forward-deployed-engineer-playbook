# Incident 3: Duplicate Tool Side Effect

> **Classification:** Required  
> **Target:** FDE II–IV


## Initial signal

A timeout caused the agent to retry a payment adjustment without an idempotency key.

## Candidate challenge

State immediate containment, customer and internal communication, evidence to preserve, hypotheses, diagnostic sequence, safe recovery, validation, and long-term prevention. Distinguish confirmed facts from assumptions. Define who has rollback authority and what business impact is measured.

## Strong response outline

Stop action execution, reconcile duplicates, compensate safely, add idempotency and operation status lookup, separate timeout from failure, and require approval for high-impact retries.

## Scoring traps

A weak answer begins with root-cause speculation, edits prompts before containment, or omits customer impact. A strong answer protects users first, preserves evidence, narrows the fault domain with traces and version data, validates recovery, and converts the failure into monitoring, tests, ownership, and process changes.
