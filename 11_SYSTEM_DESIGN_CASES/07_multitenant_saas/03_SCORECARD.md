# Case 7 Scorecard — Multi-Tenant SaaS Assistant

> **Classification:** Required  
> **Target:** FDE II–IV

Pass requires **35/40** and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Tenancy identity | User/model tenant ID | Header check | Trusted tenant and role claims | End-to-end signed scope and break-glass model |
| Isolation | Prompt separation | Tenant filter | Data/index/cache/session partition | Tiered topology with negative conformance tests |
| Control plane | Config file | Admin settings | Versioned effective config | Policy precedence and safe propagation |
| Connectors | Accept documents | Basic schema | Tenant/ACL/owner publication gate | Conformance, quarantine, deletion lifecycle |
| Tools/MCP | Arbitrary servers | Shared allow-list | Tenant-specific approved capabilities | Registration, revocation, output trust, side-effect classes |
| Quotas | Autoscale | Rate limit | Per-tenant token/concurrency/cost | Fair scheduling, contracted capacity, anomaly response |
| Evaluation | Platform average | Tenant tests | Platform plus tenant critical slices | Canary across tiers and automatic isolation fails |
| Incident response | Flush cache | Investigate | Containment and impact scope | Customer evidence, regression matrix, policy review |
| Economics | Token billing | Cost by tenant | Full tier cost and margins | Prices customization and operational externalities |
| Strategy | One architecture | Dedicated option | Shared contracts plus tiers | Balances platform leverage and justified exceptions |

## Automatic fails

- Trusts tenant scope from model or user text.
- Uses a cache without tenant/authorization versioning.
- Publishes unlabeled connector content.
- Lets tenant prompts override platform security.
- Allows unreviewed arbitrary MCP servers.

## Remediation

Design three service tiers and state exactly which components are shared, partitioned, or dedicated, including the operational and pricing consequences.
