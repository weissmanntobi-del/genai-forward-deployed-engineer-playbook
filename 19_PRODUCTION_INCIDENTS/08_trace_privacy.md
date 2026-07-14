# Incident 8: Sensitive Data in Traces

> **Classification:** Required  
> **Target:** FDE II–IV


## Initial signal

Full prompts and tool results containing personal data were logged to a shared observability project.

## Candidate challenge

State immediate containment, customer and internal communication, evidence to preserve, hypotheses, diagnostic sequence, safe recovery, validation, and long-term prevention. Distinguish confirmed facts from assumptions. Define who has rollback authority and what business impact is measured.

## Strong response outline

Restrict access, stop verbose capture, assess exposure, apply redaction and sampling, define retention, separate security audit from debugging data, and test telemetry schemas.

## Scoring traps

A weak answer begins with root-cause speculation, edits prompts before containment, or omits customer impact. A strong answer protects users first, preserves evidence, narrows the fault domain with traces and version data, validates recovery, and converts the failure into monitoring, tests, ownership, and process changes.
