# Evaluation and Release Control Loop

> **Classification:** Reference  
> **Target:** All levels

```mermaid
flowchart LR
CH[Prompt model index tool change] --> OFF[Offline regression suite]
OFF --> SAFE{Critical safety pass?}
SAFE -->|No| BLOCK[Block release]
SAFE -->|Yes| QUAL{Quality latency cost pass?}
QUAL -->|No| BLOCK
QUAL -->|Yes| CAN[Canary]
CAN --> MON[Trace and monitor]
MON --> HEALTH{Healthy and valuable?}
HEALTH -->|No| RB[Rollback]
HEALTH -->|Yes| FULL[Controlled rollout]
RB --> OFF
```
Average quality cannot override an authorization or unsafe-action failure.
