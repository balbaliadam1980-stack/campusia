"""Base de connaissances : chargement du corpus et recherche de passages."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ..config import settings
from .bm25 import BM25Index
from .chunker import Chunk, load_corpus


@dataclass
class Passage:
    chunk: Chunk
    score: float

    def render(self) -> str:
        return f"[source: {self.chunk.id}]\n{self.chunk.text}"


class KnowledgeBase:
    def __init__(self, directory: Path | None = None):
        self.directory = directory or settings.corpus_dir
        self.reload()

    def reload(self) -> None:
        self.chunks = load_corpus(self.directory, settings.chunk_size, settings.chunk_overlap)
        self.index = BM25Index([f"{c.title} {c.text}" for c in self.chunks])

    def search(self, query: str, k: int | None = None) -> list[Passage]:
        hits = self.index.search(query, k or settings.top_k)
        return [Passage(self.chunks[i], s) for i, s in hits]

    def sources(self) -> list[str]:
        return sorted({c.source for c in self.chunks})
