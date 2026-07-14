# Case 3: Deep Answer Key — Healthcare Referral Intake

> **Classification:** Required  
> **Target:** FDE II–IV

## 1. Scope and safety boundary

The MVP classifies referral document type, extracts a narrow set of administrative fields, highlights page-level evidence, validates formats, and routes uncertain or missing fields to staff. It does not diagnose, determine clinical urgency, deny coverage, or write confirmed values into the clinical record without human approval. The request to prioritize urgent patients is a separate clinical decision-support use case requiring clinical governance, validated criteria, and a different risk assessment.

The pilot should target two document types and the highest-volume languages before expanding to all 24 fields and six languages.

## 2. Current workflow and baseline

Map intake from document arrival through scheduling. Separate machine-processing time, staff work, queue delay, and external verification. Baseline by clinic, format, language, scan quality, and field:

- Volume and arrival bursts.
- Median and p90 intake delay.
- Minutes of manual extraction and verification.
- Missing-field and correction rate.
- Downstream scheduling delay.
- Field-level precision, recall, and abstention.
- Percentage routed for manual review.
- Rework caused by incorrect extraction.

The business target is reduced delay and rework while preserving field correctness and patient safety.

## 3. Architecture

1. Documents arrive through controlled channels and receive an immutable intake ID.
2. A malware/file validation stage checks type, size, corruption, and duplication.
3. The canonical document is encrypted in a regional controlled store with retention policy.
4. A processing job detects language, document type, page structure, and image quality.
5. OCR/document extraction produces text, coordinates, confidence, and page references.
6. A field extraction model receives only required pages or regions and returns a strict schema.
7. Deterministic validators check dates, identifiers, code formats, and cross-field consistency.
8. A policy layer assigns each field: accepted, needs review, or unavailable.
9. The staff UI displays original evidence beside the extracted value and records edits.
10. Approved values are sent to downstream systems through idempotent integration.

Preserve lineage from final value to document, page, bounding region, model/parser version, validator, reviewer, and timestamp.

## 4. Sensitive-data controls

Use regional processing according to policy, short-lived service identity, least privilege, encryption, and controlled network paths. Minimize data sent to each component. Development and evaluation should use approved de-identified or synthetic data where feasible. Logs and traces contain intake IDs or hashes, field names, confidence, latency, error class, and version metadata rather than raw health data.

Define retention for originals, derived text, thumbnails, extracted fields, model requests, and reviewer feedback. Deletion or correction must propagate to derived artifacts according to policy.

## 5. Prompt injection and document trust

Free-text notes are untrusted document content. Instructions such as “mark urgent” cannot change application policy. Separate extraction instructions from document text, use structured output, and permit only the predefined field schema. The model may extract that the note contains the word “urgent,” but a deterministic policy prevents that text from setting a clinical priority field. Add adversarial document fixtures to the regression suite.

## 6. Field-level confidence and evaluation

Do not use one document-level confidence score. Evaluate each field by format, language, clinic, and quality slice. Metrics include exact match or domain-specific normalization, precision, recall, false acceptance, abstention, and reviewer correction rate.

For insurance member ID, false acceptance may be more costly than abstention. Set a high acceptance threshold and route uncertain values for review. The language-specific failure blocks automated acceptance for that language while allowing other validated fields or languages to continue. Perform error analysis on OCR, layout, font, normalization, and labels.

Include:

- Clear scans, low-resolution faxes, photos, handwriting, rotated pages.
- Missing pages and duplicate pages.
- Multilingual and mixed-language forms.
- Contradictory values across pages.
- Adversarial instructions.
- Empty, corrupted, and unsupported files.

## 7. Human review design

Show the original page crop next to each field, confidence or review reason, and validation errors. Order the review queue by operational need, not model-created clinical urgency. Allow keyboard-efficient corrections and capture structured reasons such as OCR error, wrong field mapping, outdated form, or missing document.

Measure reviewer time and automation bias. Sample automatically accepted fields for quality review. Staff must be able to access the original document during system degradation.

## 8. Queue and reliability

Use asynchronous jobs with idempotent intake IDs, retry policy, dead-letter handling, and checkpointed stages. Set maximum retry and distinguish corrupted input from transient dependency failure. Apply backpressure and per-clinic quotas to prevent one source from starving others.

After the regional outage and tenfold backlog:

- Pause nonessential reprocessing.
- Scale within approved limits.
- Prioritize by received time and operational commitments, not clinical inference.
- Show backlog and estimated processing status to staff.
- Allow manual fallback for time-sensitive cases.
- Monitor queue age, failure rate, and downstream capacity.

Do not bypass privacy controls or send documents to an unapproved region to recover faster.

## 9. Rollout

Start in shadow mode: extract fields without changing staff workflow and compare against verified outcomes. Then enable review assistance for a small trained cohort. Automatically accept only fields that meet strict per-slice thresholds and have deterministic validation. Expand by field and language, not by a single overall score.

Stop conditions include sensitive-data exposure, incorrect downstream writes, unacceptable false acceptance in any critical slice, or inability to reconstruct lineage.

## 10. Economics

Value comes from reduced intake delay, less manual extraction, lower rework, and earlier scheduling. Costs include document processing, model calls, storage, human review, integration, security, labeling, and operations. Model the percentage of fields auto-accepted versus reviewed; a high extraction rate with low auto-acceptance may not produce the claimed savings.

Quantify conservative and base scenarios. Include the operational cost of maintaining templates, language coverage, and quality review.

## 11. Alternatives

Template/rules extraction may outperform a generative model for stable forms. A hybrid design can use deterministic parsers for standardized forms and a multimodal model for variable documents. If handwriting quality is inadequate, preserve manual review or use a specialized path rather than hiding the limitation.

## 12. Executive recommendation

“Pilot administrative extraction for two document types and two languages. Every field will retain page-level evidence, deterministic validation, and human confirmation. Clinical prioritization is excluded. We will expand only field-by-field when false acceptance, abstention, reviewer effort, and intake delay meet agreed thresholds. A language-specific failure blocks that slice, not necessarily the whole pilot, while privacy or lineage failures block release.”

## 13. Calibration

**Automatic fail:** lets document instructions modify system policy, claims to prioritize patients without clinical governance, or uses one aggregate accuracy score.

**Weak:** “Use OCR, Gemini, confidence, and human review.”

**Acceptable:** defines structured extraction, evidence, per-field thresholds, and manual fallback.

**Strong:** designs lineage, slice-specific acceptance, adversarial document tests, queue recovery, and privacy-safe operations.

**Exceptional:** separates administrative and clinical decisions, chooses hybrid extraction by document stability, and explains why high overall precision does not justify automatic acceptance for a failing language-field slice.
