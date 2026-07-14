# Optional Google ADK support-agent example

> **Classification:** Optional  
> **Target:** FDE II–IV

This intentionally small example demonstrates an ADK agent with one synthetic read-only tool. Install the current official `google-adk` package, set `GOOGLE_FDE_MODEL` to a model identifier that is available in your environment, authenticate according to current official documentation, and run it only with synthetic data.

The example is not production-complete. Add workload identity, delegated authorization, tool timeouts, idempotency, output validation, policy callbacks, traces, evaluation, release controls, and an incident plan before connecting an enterprise system.
