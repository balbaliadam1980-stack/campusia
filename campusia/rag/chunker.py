"""Chargement et découpage des supports de cours (Markdown, texte, PDF)."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Chunk:
    id: str          # ex. "reseaux-tcp-ip.md#3"
    source: str      # nom du fichier
    title: str       # dernier titre Markdown rencontré
    text: str


def load_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    return path.read_text(encoding="utf-8")


def split_sections(text: str) -> list[tuple[str, str]]:
    """Coupe un document Markdown par titres ; renvoie (titre, contenu)."""
    sections: list[tuple[str, str]] = []
    title, buf = "Introduction", []
    for line in text.splitlines():
        m = re.match(r"^#{1,4}\s+(.*)", line)
        if m:
            if "".join(buf).strip():
                sections.append((title, "\n".join(buf).strip()))
            title, buf = m.group(1).strip(), []
        else:
            buf.append(line)
    if "".join(buf).strip():
        sections.append((title, "\n".join(buf).strip()))
    return sections


def chunk_text(text: str, size: int = 700, overlap: int = 120) -> list[str]:
    """Fenêtre glissante sur les phrases, avec recouvrement."""
    sentences = re.split(r"(?<=[.!?:])\s+", text.replace("\n", " "))
    chunks, current = [], ""
    for s in sentences:
        if len(current) + len(s) + 1 > size and current:
            chunks.append(current.strip())
            current = current[-overlap:] + " " + s if overlap else s
        else:
            current = f"{current} {s}" if current else s
    if current.strip():
        chunks.append(current.strip())
    return chunks


def load_corpus(directory: Path, size: int = 700, overlap: int = 120) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(directory.glob("*")):
        if path.suffix.lower() not in {".md", ".txt", ".pdf"}:
            continue
        n = 0
        for title, body in split_sections(load_text(path)):
            for piece in chunk_text(body, size, overlap):
                chunks.append(Chunk(f"{path.name}#{n}", path.name, title, piece))
                n += 1
    return chunks
