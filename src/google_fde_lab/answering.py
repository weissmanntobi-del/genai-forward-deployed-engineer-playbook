from __future__ import annotations

from .models import Citation, SearchHit


def construct_grounded_answer(
    hits: list[SearchHit], max_sources: int = 2
) -> tuple[str, tuple[Citation, ...]]:
    useful = [h for h in hits if h.score > 0.01][:max_sources]
    if not useful:
        return "I do not have enough authorized evidence to answer.", ()
    answer = " ".join(h.chunk.text for h in useful)
    citations = tuple(Citation(h.chunk.source, h.chunk.id) for h in useful)
    return answer, citations
