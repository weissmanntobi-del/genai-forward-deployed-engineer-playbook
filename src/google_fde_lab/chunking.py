from __future__ import annotations

import re

from .models import Chunk, Document


def _tokens(text: str) -> list[str]:
    return re.findall(r"\S+", text)


def chunk_document(document: Document, chunk_size: int = 90, overlap: int = 18) -> list[Chunk]:
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Require chunk_size > overlap >= 0")
    words = _tokens(document.text)
    if not words:
        return []
    chunks: list[Chunk] = []
    start = 0
    index = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(
            Chunk(
                id=f"{document.id}:c{index}",
                document_id=document.id,
                text=" ".join(words[start:end]),
                source=document.source,
                allowed_groups=document.allowed_groups,
                metadata={**document.metadata, "start_token": start, "end_token": end},
            )
        )
        if end == len(words):
            break
        start = end - overlap
        index += 1
    return chunks


def chunk_documents(
    documents: list[Document], chunk_size: int = 90, overlap: int = 18
) -> list[Chunk]:
    return [chunk for doc in documents for chunk in chunk_document(doc, chunk_size, overlap)]
