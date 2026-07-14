from __future__ import annotations

from .answering import construct_grounded_answer
from .cost import estimate_cost
from .guardrails import inspect_prompt
from .models import CopilotResponse
from .observability import TraceRecorder
from .retrieval import InMemoryVectorIndex


class SupportCopilot:
    def __init__(self, index: InMemoryVectorIndex, traces: TraceRecorder | None = None):
        self.index = index
        self.traces = traces or TraceRecorder()

    def answer(
        self, query: str, user_groups: frozenset[str] = frozenset({"all"})
    ) -> CopilotResponse:
        trace_id = self.traces.new_trace_id()
        with self.traces.span(trace_id, "guardrail"):
            decision = inspect_prompt(query)
        if not decision.allowed:
            return CopilotResponse(
                "Request blocked by safety controls.", (), trace_id, True, decision.reasons, 0.0
            )
        with self.traces.span(trace_id, "retrieval", groups=sorted(user_groups)):
            hits = self.index.search(query, user_groups, top_k=4)
        with self.traces.span(trace_id, "grounded_answer"):
            answer, citations = construct_grounded_answer(hits)
        cost = estimate_cost(
            len(query.split()) + sum(len(h.chunk.text.split()) for h in hits), len(answer.split())
        )
        return CopilotResponse(answer, citations, trace_id, False, (), cost)
