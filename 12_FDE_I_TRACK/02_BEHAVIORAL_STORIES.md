# FDE I Behavioral Calibration

> **Classification:** Required  
> **Target:** FDE I

Prepare four stories that demonstrate direct contribution rather than broad team success.

## Story 1: debugging under uncertainty

Show the failing behavior, hypotheses, evidence inspected, fix, regression test, and what you learned. A target answer names the exact component you changed.

## Story 2: requirement clarification

Describe an ambiguous request you converted into inputs, outputs, constraints, and acceptance criteria. Show how clarification prevented rework.

## Story 3: quality or security escalation

Explain when you stopped or escalated work because a test, access boundary, or data issue was unsafe. Avoid presenting escalation as passivity; show evidence and a proposed next step.

## Story 4: user feedback

Show how a user’s difficulty changed the implementation or interface and how you measured improvement.

## Answer structure

Use Context → Your responsibility → Constraint → Options → Action → Evidence → Learning. Keep the team context brief. The interviewer must be able to identify what you personally implemented, tested, or decided.

## Weak versus strong

**Weak:** “We had a bug, worked together, and fixed it.”

**Strong:** “I reproduced the cross-group retrieval failure, traced it to a default `all` label, changed missing ACL behavior to deny, added two negative tests, and documented a migration check for existing documents.”
