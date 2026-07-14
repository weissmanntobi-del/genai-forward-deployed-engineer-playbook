# MCP and Enterprise Trust Boundaries

> **Classification:** Reference  
> **Target:** All levels

```mermaid
flowchart LR
AG[Agent identity] --> GW[Capability gateway]
GW --> AUTH[Authorization and delegation]
AUTH --> MCP[MCP server]
MCP --> AD[Legacy API adapter]
AD --> SYS[Enterprise system]
MCP --> LOG[Audit evidence]
SYS --> VAL[Output validation]
VAL --> AG
REV[Revocation and policy] --> GW
```
Protocol interoperability is contained by capability scope, versioning, validation, and revocation.
