"""Split long text into  overlapping chunks, keeping paragraphs together"""

from collections.abc import Iterable, Iterator


def split_long_paragraph(paragraph: str, *, size: int, overlap: int) -> list[str]:
    """cut 1 paragraph that is too long into windows of size chars"""
    step = size - overlap
    last_start = max(len(paragraph) - overlap, 1)
    return [paragraph[i : i + size] for i in range(0, last_start, step)]


def iter_chunks(
    paragraphs: Iterable[str], *, max_chars: int = 500, overlap: int = 50
) -> Iterator[str]:
    """Yield chunks one at a time from any source of paragraphs.

    Same logic as Day 2, but `yield` instead of `chunks.append`,
    so it works on a list in memory or a file streamed from disk.
    """
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")
    if not 0 <= overlap < max_chars:
        raise ValueError("overlap must be >= 0 and smaller than max_chars")

    current = ""
    for para in paragraphs:
        if len(para) > max_chars:
            if current:
                yield current
                current = ""
            yield from split_long_paragraph(para, size=max_chars, overlap=overlap)
            continue

        candidate = f"{current}\n\n{para}" if current else para
        if len(candidate) <= max_chars:
            current = candidate
        else:
            yield current
            tail = current[-overlap:] if overlap else ""
            with_tail = f"{tail}\n\n{para}"
            current = with_tail if tail and len(with_tail) <= max_chars else para

    if current:
        yield current


def chunk_text(text: str, *, max_chars: int = 500, overlap: int = 50) -> list[str]:
    """Return chunks of at most `max_chars` characters (Day 2's function).

    Paragraphs (separated by a blank line) are kept whole when they fit.
    Each new chunk starts with the last `overlap` characters of the previous one.
    """
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    return list(iter_chunks(paragraphs, max_chars=max_chars, overlap=overlap))


print(
    chunk_text(
        "Python is great.\n\nFastAPI is fast.\n\nPostgres stores data.",
        max_chars=40,
        overlap=8,
    )
)

print(split_long_paragraph("0123456789", size=4, overlap=1))
# print(chunk_text("hi", max_chars=10, overlap=10)) throws value error
# print(chunk_text("hi", 10, 10))
# throws type error cuz we passed positional args instead of keyword args
