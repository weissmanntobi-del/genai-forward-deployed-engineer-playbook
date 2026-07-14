from google_fde_lab.embeddings import DeterministicHashEmbeddingProvider
from google_fde_lab.models import Chunk
from google_fde_lab.retrieval import InMemoryVectorIndex, cosine


def build():
    index = InMemoryVectorIndex(DeterministicHashEmbeddingProvider())
    index.add(
        [
            Chunk("a", "a", "retrieval authorization citations tenant", "a", frozenset({"all"})),
            Chunk("b", "b", "security secret isolation", "b", frozenset({"security"})),
            Chunk("c", "c", "cost latency budget", "c", frozenset({"all"})),
        ]
    )
    return index


def test_cosine_identity():
    assert cosine([1, 0], [1, 0]) == 1


def test_relevant_result_first():
    assert build().search("authorization citations", frozenset({"all"}))[0].chunk.id == "a"


def test_acl_filters_restricted_chunk():
    assert "b" not in [h.chunk.id for h in build().search("secret", frozenset({"all"}))]


def test_acl_allows_group():
    assert build().search("secret", frozenset({"security"}))[0].chunk.id == "b"


def test_zero_top_k():
    assert build().search("cost", frozenset({"all"}), 0) == []


def test_stable_tie_breaking():
    index = InMemoryVectorIndex(DeterministicHashEmbeddingProvider())
    index.add(
        [
            Chunk("b", "b", "same", "s", frozenset({"all"})),
            Chunk("a", "a", "same", "s", frozenset({"all"})),
        ]
    )
    assert [h.chunk.id for h in index.search("same", frozenset({"all"}), 2)] == ["a", "b"]
