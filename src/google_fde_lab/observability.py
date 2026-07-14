from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field
from time import perf_counter
from uuid import uuid4


@dataclass
class Span:
    name: str
    duration_ms: float
    attributes: dict[str, object] = field(default_factory=dict)


class TraceRecorder:
    def __init__(self):
        self.traces: dict[str, list[Span]] = {}

    @contextmanager
    def span(self, trace_id: str, name: str, **attributes: object):
        start = perf_counter()
        try:
            yield
        finally:
            self.traces.setdefault(trace_id, []).append(
                Span(name, (perf_counter() - start) * 1000, attributes)
            )

    def new_trace_id(self) -> str:
        return uuid4().hex
