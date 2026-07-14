# Weak vs Strong Interview Signals

> **Classification:** Required  
> **Target:** All levels


**Weak:** “I would use Vertex AI, a vector database, and monitoring because they are scalable.” This names products without establishing requirements, permissions, evaluation, or failure behavior.

**Strong:** “I would first baseline ticket resolution time and identify which sources each support role may access. For the MVP, I would retrieve from two controlled collections, enforce group filters before ranking, require citations, and abstain below an evidence threshold. I would evaluate retrieval recall, answer groundedness, access leakage, p95 latency, and cost per resolved case before a 5% canary.”

**Why the strong answer works:** it starts from workflow value, defines scope, makes authorization explicit, separates retrieval from generation quality, sets measurable release criteria, and explains rollout. The exact products can change without weakening the reasoning.
