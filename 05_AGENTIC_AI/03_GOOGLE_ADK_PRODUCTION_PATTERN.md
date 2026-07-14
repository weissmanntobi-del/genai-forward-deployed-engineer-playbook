# Google ADK Production Pattern

> **Classification:** Required  
> **Target:** FDE II–IV


Google’s Agent Development Kit offers constructs for agents, tools, sessions, memory, evaluation, deployment, MCP, and A2A integration. Treat the framework as an implementation aid rather than a substitute for architecture.

A production ADK design should define: agent responsibility and non-goals; model configuration; tool schemas and authentication; session and memory retention; callbacks or plugins for policy and telemetry; step, time, and spend limits; confirmation for consequential actions; evaluation cases; deployment identity; and rollback. Keep business authorization outside natural-language instructions.

The optional example in `examples/google_adk_support_agent` exposes one synthetic read-only tool. Before connecting a real system, add delegated identity, argument validation, timeout, idempotency, output validation, traces, and adversarial tests. Compare a single agent, workflow agents, and deterministic orchestration before choosing a multi-agent topology.
