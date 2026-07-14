# Agent Tool Safety Boundary

> **Classification:** Reference  
> **Target:** All levels

```mermaid
flowchart TD
Q[User intent] --> PL[Planner]
PL --> PO[Policy check]
PO -->|Denied| REF[Refuse or escalate]
PO -->|Allowed| AR[Argument validation]
AR --> AP{Human approval required?}
AP -->|Yes| HU[Approval]
AP -->|No| EX[Execute]
HU --> EX
EX --> AU[Audit and trace]
AU --> ST[State update]
ST --> AN[Answer]
```
Tool descriptions and outputs are untrusted; identity, authority, limits, and reversibility remain explicit.
