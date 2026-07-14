# FDE III Behavioral Calibration

> **Classification:** Required  
> **Target:** FDE III

Prepare stories with multi-team stakes and production consequences.

## Required stories

1. **Production incident:** containment, technical diagnosis, customer communication, and mechanism created afterward.
2. **Risk versus launch pressure:** how you blocked or changed a release while preserving the business path.
3. **Senior stakeholder conflict:** how evidence resolved disagreement across security, product, and operations.
4. **Adoption failure:** how you diagnosed workflow behavior rather than blaming users.
5. **Reusable pattern:** how one customer lesson became a reference implementation, policy, or test used elsewhere.

## Calibration

Name the decision you owned, the mechanism you changed, and the evidence that proved the result. Avoid heroic narratives where only you could solve the problem; strong leadership creates systems that reduce repeated heroics.

**Strong example:** “After an agent repeated a side-effect tool following a timeout, I stopped the feature, led reconciliation of affected records, introduced idempotency and unknown-state handling in the shared tool contract, and added a trajectory regression suite adopted by three teams.”
