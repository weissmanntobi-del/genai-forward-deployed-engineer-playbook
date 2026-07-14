# Optional Vertex AI and Governed Tool Path

> **Classification:** Optional  
> **Target:** FDE II–IV

This example wires the Google Gen AI SDK into the same application-controlled orchestration used by the deterministic tests. The SDK may return function calls, but automatic function execution is disabled. `FullSupportCopilot` validates call budgets and repetition; `ToolRegistry` enforces allow-listing and human approval; tool output returns to the model as untrusted, structured evidence.

## Run the offline full path

```bash
python -m pip install -e '.[dev]'
PYTHONPATH=src python scripts/run_full_demo.py
```

## Run with Vertex AI

Set `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`, and an explicit model identifier, then construct:

```python
client = VertexAIGenerationClient(project, location, model)
service = build_full_service("data/knowledge_base", generation_client=client)
response = service.answer("Check ticket INC-42")
```

Cloud execution is optional and is not claimed by the offline verification report. Validate current model availability, region, quota, IAM, data policy, and SDK documentation in the target environment.

## Production gaps intentionally visible

The example uses an in-memory index and synthetic tools. A real deployment still needs persistent state, domain authorization, managed secrets, network controls, OpenTelemetry export, deployment infrastructure, load/failure tests, cost controls, and credentialed integration tests.
