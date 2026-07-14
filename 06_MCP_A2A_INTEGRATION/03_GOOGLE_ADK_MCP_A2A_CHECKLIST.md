# ADK, MCP, and A2A Integration Checklist

> **Classification:** Required  
> **Target:** FDE III–IV


When using ADK integrations with MCP or A2A, verify capability discovery, authentication, delegated authority, tenant context, tool-description trust, schema versioning, streaming and cancellation, timeout semantics, audit events, revocation, and failure isolation. Decide whether the remote agent or server is inside the same trust domain.

Do not pass an end user’s broad identity to every tool. Exchange a narrow capability where possible. Treat remote agent claims and tool outputs as untrusted inputs. Add contract tests, negative authorization tests, malicious descriptions, replay attempts, and partial-failure cases. The interview-quality answer explains why the protocol reduces integration cost and which security or operational obligations remain unchanged.
