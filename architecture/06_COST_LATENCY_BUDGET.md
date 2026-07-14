# Cost and Latency Budget

> **Classification:** Reference  
> **Target:** All levels

```mermaid
flowchart LR
REQ[Request] --> RET[Retrieval 300 ms]
RET --> MOD[Model 2500 ms]
MOD --> TOOL[Tools 1200 ms]
TOOL --> POST[Validation 300 ms]
POST --> OUT[p95 target 5 s]
REQ --> COST[Cost ledger]
RET --> COST
MOD --> COST
TOOL --> COST
POST --> COST
COST --> KPI[Cost per successful outcome]
```
Budgets make trade-offs observable and support graceful degradation rather than surprise tail latency.
