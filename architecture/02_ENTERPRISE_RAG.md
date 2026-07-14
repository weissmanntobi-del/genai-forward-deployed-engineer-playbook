# Enterprise RAG with Authorization

> **Classification:** Reference  
> **Target:** All levels

```mermaid
flowchart LR
U[Authenticated user] --> Q[Query service]
Q --> P[Policy and tenant filter]
P --> H[Hybrid retrieval]
H --> R[Reranker]
R --> C[Context builder]
C --> M[Model]
M --> V[Citation and policy validation]
V --> A[Answer or abstain]
S[Approved sources] --> I[Parse classify chunk]
I --> X[Permission-aware index]
X --> H
```
Authorization precedes generation; source lineage and negative access tests are part of the design.
