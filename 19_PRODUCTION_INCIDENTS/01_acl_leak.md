# Incident 1: Cross-Tenant Retrieval Leak

> **Classification:** Required  
> **Target:** FDE II–IV


## Initial signal

A cache key omitted tenant identity, allowing one tenant to receive a citation from another.

## Candidate challenge

State immediate containment, customer and internal communication, evidence to preserve, hypotheses, diagnostic sequence, safe recovery, validation, and long-term prevention. Distinguish confirmed facts from assumptions. Define who has rollback authority and what business impact is measured.

## Strong response outline

Disable affected cache and feature, preserve evidence, identify exposure, notify security/privacy owners, rotate or invalidate artifacts, repair keying and isolation, add negative regression tests, and review all shared stores.

## Scoring traps

A weak answer begins with root-cause speculation, edits prompts before containment, or omits customer impact. A strong answer protects users first, preserves evidence, narrows the fault domain with traces and version data, validates recovery, and converts the failure into monitoring, tests, ownership, and process changes.
