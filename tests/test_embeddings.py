import math

import pytest

from google_fde_lab.embeddings import DeterministicHashEmbeddingProvider


def test_deterministic():
    p = DeterministicHashEmbeddingProvider()
    assert p.embed_query("alpha beta") == p.embed_query("alpha beta")


def test_normalized():
    v = DeterministicHashEmbeddingProvider().embed_query("alpha beta beta")
    assert math.isclose(sum(x * x for x in v), 1.0, rel_tol=1e-9)


def test_empty_is_zero_vector():
    assert sum(DeterministicHashEmbeddingProvider().embed_query("")) == 0


def test_batch_shape():
    out = DeterministicHashEmbeddingProvider(64).embed_documents(["a", "b"])
    assert len(out) == 2 and all(len(v) == 64 for v in out)


def test_minimum_dimensions():
    with pytest.raises(ValueError):
        DeterministicHashEmbeddingProvider(16)
