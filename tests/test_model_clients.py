import pytest

from google_fde_lab.model_clients import (
    DeterministicGenerationClient,
    ScriptedGenerationClient,
    VertexAIGenerationClient,
)
from google_fde_lab.models import GenerationRequest, GenerationResult, ToolExecution


def request(query: str = "Explain evaluation") -> GenerationRequest:
    return GenerationRequest(query, "system", "[chunk_id=x] evidence")


def test_deterministic_generation_uses_evidence():
    result = DeterministicGenerationClient("fake").generate(request())
    assert result.text.startswith("fake:")
    assert not result.tool_calls


def test_deterministic_generation_requests_ticket_tool():
    result = DeterministicGenerationClient().generate(request("Check INC-42"))
    assert result.tool_calls[0].name == "lookup_ticket"
    assert result.tool_calls[0].arguments == {"ticket_id": "INC-42"}


def test_deterministic_generation_consumes_tool_result():
    req = GenerationRequest(
        "Check INC-42",
        "system",
        "evidence",
        tool_executions=(
            ToolExecution("x", "lookup_ticket", "completed", {"status": "investigating"}),
        ),
    )
    assert "investigating" in DeterministicGenerationClient().generate(req).text


def test_scripted_client_records_requests():
    client = ScriptedGenerationClient([GenerationResult("ok")])
    assert client.generate(request()).text == "ok"
    assert len(client.requests) == 1


def test_scripted_client_fails_when_exhausted():
    with pytest.raises(RuntimeError):
        ScriptedGenerationClient([]).generate(request())


def test_vertex_requires_explicit_configuration():
    with pytest.raises(ValueError):
        VertexAIGenerationClient("", "global", "model")
    with pytest.raises(ValueError):
        VertexAIGenerationClient("project", "global", "")
