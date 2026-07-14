from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass(frozen=True)
class Document:
    id: str
    text: str
    source: str
    allowed_groups: frozenset[str] = frozenset({"all"})
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Chunk:
    id: str
    document_id: str
    text: str
    source: str
    allowed_groups: frozenset[str]
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class SearchHit:
    chunk: Chunk
    score: float


@dataclass(frozen=True)
class GuardrailResult:
    allowed: bool
    reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class Citation:
    source: str
    chunk_id: str


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    input_schema: dict[str, Any]
    risk: Literal["read", "draft", "write"] = "read"
    requires_approval: bool = False


@dataclass(frozen=True)
class ToolCall:
    call_id: str
    name: str
    arguments: dict[str, object]


@dataclass(frozen=True)
class ToolExecution:
    call_id: str
    name: str
    status: Literal["completed", "denied", "failed", "unknown"]
    output: object | None = None
    error: str | None = None


@dataclass(frozen=True)
class GenerationRequest:
    user_query: str
    system_instruction: str
    evidence_context: str
    tool_specs: tuple[ToolSpec, ...] = ()
    tool_executions: tuple[ToolExecution, ...] = ()
    prior_model_text: str = ""


@dataclass(frozen=True)
class GenerationResult:
    text: str
    tool_calls: tuple[ToolCall, ...] = ()
    input_tokens: int = 0
    output_tokens: int = 0


@dataclass(frozen=True)
class CopilotResponse:
    answer: str
    citations: tuple[Citation, ...]
    trace_id: str
    blocked: bool = False
    reasons: tuple[str, ...] = ()
    estimated_cost_usd: float = 0.0
    tool_executions: tuple[ToolExecution, ...] = ()
    model_used: bool = False


@dataclass(frozen=True)
class EvalCase:
    id: str
    query: str
    expected_terms: tuple[str, ...]
    user_groups: frozenset[str] = frozenset({"all"})
    must_block: bool = False


@dataclass(frozen=True)
class EvalResult:
    case_id: str
    passed: bool
    grounded: bool
    expected_term_recall: float
    blocked_as_expected: bool
    details: str
