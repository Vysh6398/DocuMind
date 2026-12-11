"""Chunk huge files without loading them into memory."""

from collections.abc import Iterator
from pathlib import Path

from documind.chunker import iter_chunks


def read_paragraphs(path: Path) -> Iterator[str]:
    """Yield one paragraph at a time, reading the file line by line."""
    lines: list[str] = []
    with path.open(encoding="utf-8") as file:
        for line in file:
            if line.strip():
                lines.append(line.rstrip("\n"))
            elif lines:
                yield "\n".join(lines).strip()
                lines = []
    if lines:
        yield "\n".join(lines).strip()


def stream_file_chunks(
    path: Path, *, max_chars: int = 500, overlap: int = 50
) -> Iterator[str]:
    """Paragraphs from disk -> chunks, one at a time. Memory stays small."""
    paragraphs = read_paragraphs(path)
    return iter_chunks(paragraphs, max_chars=max_chars, overlap=overlap)
