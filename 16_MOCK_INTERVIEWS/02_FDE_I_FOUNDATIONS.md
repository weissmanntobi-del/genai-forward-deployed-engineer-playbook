# Mock 2: FDE I — Grounded Answer Service Foundations

> **Classification:** Required  
> **Target:** FDE I

**Duration:** 55 minutes  
**Format:** code review, debugging, and architecture explanation

## Scenario

The repository’s service retrieves chunks and returns a grounded answer. A new generation client was added, but a test shows that blocked prompts still invoke the model and a no-evidence query returns a confident answer.

## Interviewer sequence

### 0–10 minutes: read the request path

Ask the candidate to draw the current call sequence and identify where authorization, prompt inspection, retrieval, generation, citation binding, and cost estimation occur. The candidate should read code before proposing a rewrite.

### 10–25 minutes: debug two defects

Provide or describe these failing behaviors:

1. `generate()` is called before the guardrail decision.
2. Empty retrieval produces model text without citations.

Expect a small fix, tests using a fake generation client, and preservation of existing behavior. Watch for global mocking or tests that only assert strings.

### 25–35 minutes: add output contract

Ask for a structured internal result containing answer text, citations, blocked status, reasons, trace ID, and estimated cost. The candidate should explain why citations are selected from authorized hits rather than generated identifiers.

### 35–45 minutes: production questions

- How do you configure the model ID?
- What should be logged?
- What should not be logged?
- What happens on model timeout?
- How do you test without credentials?

Target FDE I answers are concrete and bounded. “Use observability” is not enough.

### 45–55 minutes: behavioral probe

“Tell me about a time a test or review exposed a risky assumption.” Require personal action, evidence, and a regression mechanism.

## Scoring

Score 0–4 for code reading, debugging, interface design, safety/grounding, and communication. Pass at 17/20.

## Strong signals

- Introduces dependency injection instead of hard-coding the client.
- Uses a recording fake to prove the model is not called.
- Abstains when evidence is insufficient.
- Names privacy-safe trace attributes.
- States that a regex guardrail is only one layer.

## Automatic fails

- Returns or logs data the caller is not authorized to read.
- Invents evidence or citations after a dependency failure.
- Removes failing tests instead of fixing the behavior.
- Treats a model prompt as an authorization boundary.

## Weak signals

- Catches every exception and returns a generic answer.
- Fabricates citations from model output.
- Calls cloud services in unit tests.
- Claims the issue is solved because the happy-path test passes.

## Remediation

Implement the same behavior with a model client that raises a timeout. Define whether the service returns authorized search evidence, an explicit unavailable message, or retries, and justify the choice.
