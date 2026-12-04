"""Split long text into  overlapping chunks, keeping paragraphs together"""


def split_long_paragraph(paragraph: str, *, size: int, overlap: int) -> list[str]:
    """cut 1 paragraph that is too long into windows of size chars"""
    step = size - overlap
    last_start = max(len(paragraph) - overlap, 1)
    return [paragraph[i : i + size] for i in range(0, last_start, step)]


def chunk_text(text: str, *, max_chars: int = 500, overlap: int = 50) -> list[str]:
    """Return chunks of at most 'max_chars' chars
    Paragraphs(seperated by a black line) are kept whole when they fit
    Each new chunk starts with the last overlap chars of the prev one
    """
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")
    if not 0 <= overlap < max_chars:
        raise ValueError("overlap must be >= 0 and smaller than max_chars")
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks: list[str] = []
    current = ""

    for para in paragraphs:
        if len(para) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            chunks.extend(split_long_paragraph(para, size=max_chars, overlap=overlap))
            continue

        candidate = f"{current}\n\n{para}" if current else para
        if len(candidate) <= max_chars:
            current = candidate
        else:
            chunks.append(current)
            tail = current[-overlap:] if overlap else ""
            with_tail = f"{tail}\n\n{para}"
            current = with_tail if tail and len(with_tail) <= max_chars else para

    if current:
        chunks.append(current)
    return chunks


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
