import pytest

from google_fde_lab.chunking import chunk_document, chunk_documents
from google_fde_lab.models import Document


def test_short_document_one_chunk():
    chunks = chunk_document(Document("d", "one two three", "s"), 5, 1)
    assert len(chunks) == 1 and chunks[0].text == "one two three"


def test_overlap_preserves_context():
    chunks = chunk_document(Document("d", " ".join(str(i) for i in range(10)), "s"), 5, 2)
    assert chunks[0].text.split()[-2:] == chunks[1].text.split()[:2]


def test_metadata_and_acl_preserved():
    doc = Document("d", "a b c", "s", frozenset({"g"}), {"x": 1})
    chunk = chunk_document(doc, 3, 0)[0]
    assert chunk.allowed_groups == frozenset({"g"}) and chunk.metadata["x"] == 1


def test_empty_document_has_no_chunks():
    assert chunk_document(Document("d", "  ", "s"), 5, 1) == []


def test_invalid_chunk_configuration():
    with pytest.raises(ValueError):
        chunk_document(Document("d", "x", "s"), 5, 5)


def test_multiple_documents():
    docs = [Document("a", "one two", "a"), Document("b", "three four", "b")]
    assert len(chunk_documents(docs, 4, 1)) == 2
