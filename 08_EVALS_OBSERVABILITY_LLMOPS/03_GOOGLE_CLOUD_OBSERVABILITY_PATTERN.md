# Google Cloud Observability Pattern

> **Classification:** Required  
> **Target:** FDE II–IV


Instrument the application with OpenTelemetry and propagate trace context across retrieval, model, policy, and tool calls. Export appropriate telemetry to Google Cloud observability services such as Cloud Trace, Cloud Logging, and Cloud Monitoring. Join technical spans with version identifiers, evaluation slice, release cohort, and anonymized workflow outcome; avoid raw sensitive prompts by default.

Create dashboards for request volume, success and abstention, policy blocks, retrieval health, tool errors, p50/p95/p99 latency, token and tool cost, and customer outcome. Alerts require owners and runbooks. Trace sampling should preserve rare safety and failure events while controlling privacy and cost. Cloud telemetry does not replace a GenAI evaluation dataset; online observation and offline evaluation answer different questions.
