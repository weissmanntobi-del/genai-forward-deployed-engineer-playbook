# FDE I Scorecard — Implementation Credibility

> **Classification:** Required  
> **Target:** FDE I

Score each category 0–4. Pass requires at least 3 in every category, 34/40 overall, and no automatic fail.

| Category | Target-level evidence |
|---|---|
| Requirement clarity | States input, output, constraints, assumption, and success check |
| Python correctness | Readable types, validation, error handling, and no hidden global behavior |
| Testing | Unit, edge, negative authorization, and deterministic end-to-end test |
| Retrieval | Explains chunking, scoring, filters, empty evidence, and citations |
| Generation | Grounded prompt/output contract and safe abstention |
| Security | Trusted identity, deny-by-default, no prompt-as-policy |
| Reliability | Timeout/error behavior and no unsafe retry |
| Cloud basics | Runtime, service identity, config, logs, and one trade-off |
| Communication | Walks through code and responds directly to a bug or challenge |
| Ownership | Fixes the component, documents limitations, and escalates correctly |

## Automatic fails

- Leaks unauthorized test content.
- Deletes or weakens a failing test to claim success.
- Uses unrestricted tool execution.
- Fabricates an API or service behavior instead of stating uncertainty.

## Evidence rule

A score of 4 requires working evidence or a precise debugging demonstration, not only a polished explanation.
