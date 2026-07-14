# Verification Report — Version 2.0

> **Classification:** Reference  
> **Target:** All levels

## Verified release evidence

Executed on **2026-07-15** with Python 3.13 in the deterministic offline configuration.

| Verification | Result |
|---|---|
| Ruff static checks | Passed with no reported violations |
| Python and repository-quality tests | 63 passed |
| Substantive product-quality audit | 32 of 32 checks passed |
| Internal modeled premium-quality estimate | 4.6/5, capped and explicitly non-external |
| Core module depth | Eight of eight at or above the asset-specific 900-word threshold |
| Case prompts | Eight differentiated prompts; minimum 220 words and required interview structure |
| Worked case answers | Eight of eight above 1,000 words; required calibration and domain evidence present |
| Mock interviews | Eight differentiated mocks; minimum 350 words with scoring, automatic fails, and remediation |
| Level calibration | Four distinct roadmaps, scorecards, behavioral guides, and boundary documents |
| Full orchestration tests | Eight behavioral tests covering generation, tools, approval, abstention, repetition, and tracing |
| Red-team workbook data | 25 fixtures, 25 categories, 18 expected controls |
| Deterministic evaluation | Six of six cases passed |
| Technical release gate | Passed at 100%, above the configured 90% threshold |
| Content and package validation | Metadata, placeholders, relative links, fixture uniqueness, and manifest consistency passed |

## Readiness thresholds

The 90% threshold above is a technical evaluation release gate. Candidate readiness uses a separate human evidence policy: at least 80% in every scored category, 85% overall, two consecutive passing mocks, a passing capstone, and no automatic-fail condition.

## What this verification does not prove

- It does not certify the FDE I–IV mapping as an official Google rubric.
- It does not validate every optional Vertex AI configuration, region, quota, model version, IAM policy, or organization constraint.
- It does not replace credentialed integration, security, load, failure, privacy, or cost testing.
- It does not establish an external 4.6-star buyer rating or guarantee an interview outcome.
- It does not reproduce the calibration of a live trained interviewer.

## Reproduction commands

```bash
python -m pip install -e '.[dev]'
python -m ruff check .
python -m pytest -q
python scripts/quality_audit.py
python scripts/validate_content.py
PYTHONPATH=src python scripts/run_evals.py
PYTHONPATH=src python scripts/run_full_demo.py
```
