# Google Cloud Security Control Mapping

> **Classification:** Required  
> **Target:** FDE II–IV


Map controls to threats rather than listing services. IAM and service identities constrain who may call resources. VPC Service Controls can reduce data exfiltration paths for supported Google-managed services. Secret Manager protects application secrets. Cloud Audit Logs and application audit events support accountability. Model Armor can inspect prompts, responses, files, and agent interactions for threats such as prompt injection and sensitive-data leakage. Application controls still enforce tenant authorization, tool capability, approvals, and business policy.

For every control, document configuration owner, enforcement point, bypass paths, telemetry, failure mode, test case, and incident response. A managed security product is one layer; it does not prove safe tool execution or correct customer authorization. Verify product support and limitations for the chosen region and architecture before promising a control to a customer.
