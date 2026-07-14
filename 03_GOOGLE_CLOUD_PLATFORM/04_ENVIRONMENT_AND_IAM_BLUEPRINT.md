# Google Cloud Environment and IAM Blueprint

> **Classification:** Required  
> **Target:** FDE II–IV


Use separate development, test, and production projects or an equivalent isolation model. Give workloads dedicated service identities, grant narrow permissions, separate deployment authority from runtime authority, and avoid long-lived service-account keys. Define ingress and egress, secrets, audit logs, customer-managed encryption requirements, and emergency access.

For a GenAI workflow, draw the principal chain: end user → application identity → retrieval identity → model caller → tool-specific delegated identity. State where tenant and purpose claims are validated. VPC Service Controls can reduce exfiltration risk for supported managed services, but it complements rather than replaces IAM and must be checked against supported-service limitations. Test denied paths and operational recovery, not only successful calls.
