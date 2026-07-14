# Canonical Python Engineering Lab Guide

> **Classification:** Required  
> **Target:** All levels


The lab demonstrates production contracts in a deterministic offline system. It includes chunking, a truthfully named feature-hashing baseline, pluggable neural or Vertex AI embeddings, hybrid retrieval, query-time access filtering, prompt controls, allow-listed tools, tracing, cost estimates, evaluation, and a release gate.

Run `make all`, `make demo`, and `make evals`. Then complete the extensions: add a failing authorization regression; implement a persistent index interface; add tool timeout and idempotency behavior; create an evaluation slice; instrument p95 latency; and write an ADR for moving from the offline baseline to a managed production architecture. Optional cloud adapters are not exercised by default tests.
