from __future__ import annotations

import re
from math import fsum

from .embeddings import EmbeddingProvider
from .models import Chunk, SearchHit


def cosine(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError("vector dimensions must match")
    return fsum(x * y for x, y in zip(a, b, strict=True))


def _terms(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9_]+", text.lower()))


class InMemoryVectorIndex:
    def __init__(self, provider: EmbeddingProvider):
        self.provider = provider
        self.chunks: list[Chunk] = []
        self.vectors: list[list[float]] = []

    def add(self, chunks: list[Chunk]) -> None:
        self.chunks.extend(chunks)
        self.vectors.extend(self.provider.embed_documents([c.text for c in chunks]))

    def search(self, query: str, user_groups: frozenset[str], top_k: int = 4) -> list[SearchHit]:
        if top_k <= 0:
            return []
        query_vector = self.provider.embed_query(query)
        query_terms = _terms(query)
        hits: list[SearchHit] = []
        for chunk, vector in zip(self.chunks, self.vectors, strict=True):
            if "all" not in chunk.allowed_groups and not (chunk.allowed_groups & user_groups):
                continue
            lexical = len(query_terms & _terms(chunk.text)) / max(1, len(query_terms))
            semantic = max(0.0, cosine(query_vector, vector))
            score = 0.65 * lexical + 0.35 * semantic
            hits.append(SearchHit(chunk=chunk, score=score))
        return sorted(hits, key=lambda h: (-h.score, h.chunk.id))[:top_k]
