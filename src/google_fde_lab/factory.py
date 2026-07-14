from __future__ import annotations

from pathlib import Path

from .chunking import chunk_documents
from .embeddings import DeterministicHashEmbeddingProvider
from .full_service import FullSupportCopilot
from .model_clients import DeterministicGenerationClient, GenerationClient
from .models import Document
from .retrieval import InMemoryVectorIndex
from .service import SupportCopilot
from .tools import ToolRegistry, default_registry


def load_documents(directory: str | Path) -> list[Document]:
    docs = []
    for path in sorted(Path(directory).glob("*.txt")):
        first, *rest = path.read_text(encoding="utf-8").splitlines()
        groups = (
            frozenset(group.strip() for group in first.removeprefix("groups:").split(","))
            if first.startswith("groups:")
            else frozenset({"all"})
        )
        text = "\n".join(rest) if first.startswith("groups:") else "\n".join([first, *rest])
        docs.append(Document(path.stem, text, path.name, groups))
    return docs


def build_index(directory: str | Path) -> InMemoryVectorIndex:
    docs = load_documents(directory)
    index = InMemoryVectorIndex(DeterministicHashEmbeddingProvider())
    index.add(chunk_documents(docs, 70, 12))
    return index


def build_service(directory: str | Path) -> SupportCopilot:
    return SupportCopilot(build_index(directory))


def build_full_service(
    directory: str | Path,
    generation_client: GenerationClient | None = None,
    tool_registry: ToolRegistry | None = None,
) -> FullSupportCopilot:
    return FullSupportCopilot(
        index=build_index(directory),
        generation_client=generation_client or DeterministicGenerationClient(),
        tool_registry=tool_registry or default_registry(),
    )
