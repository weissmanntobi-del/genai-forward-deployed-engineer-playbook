# Google Cloud GenAI Production Decision Map

> **Classification:** Required  
> **Target:** FDE II–IV


This map is intentionally decision-led. Verify regional availability, quotas, pricing, model identifiers, and service support in current official documentation.

| Concern | Google Cloud building blocks to evaluate | FDE decision question |
|---|---|---|
| Model and multimodal inference | Gemini models through Vertex AI and the Google Gen AI SDK | Which quality, latency, residency, and version-control requirements apply? |
| Agent construction | Agent Development Kit or an explicit orchestration layer | Is adaptive planning justified, and where are tool authority and state bounded? |
| Data and analytics | BigQuery, Cloud Storage, operational databases, governed connectors | Who owns truth, permissions, deletion, freshness, and lineage? |
| Serving | Vertex AI managed agent/runtime options, Cloud Run, or GKE | Does the team need managed lifecycle, container control, private networking, or custom sidecars? |
| Identity and secrets | IAM, service accounts, Workload Identity, Secret Manager | Which principal acts at each retrieval and tool boundary? |
| Exfiltration controls | VPC Service Controls where supported, network egress controls, project boundaries | Which data movements must be impossible or explicitly approved? |
| Runtime AI protection | Model Armor and application-specific policies | Which prompt, response, file, and agent interactions require inspection? |
| Observability | OpenTelemetry, Cloud Trace, Cloud Logging, Cloud Monitoring, audit logs | Can operators connect quality, policy, latency, tools, and customer impact without logging sensitive content? |

A strong architecture is not “all managed services.” It is the minimum governed set that meets the workflow, team, risk, and operating constraints. Document alternatives and production gaps in an ADR.
