"""Day 4 'done when': chunk a ~200 MB file and report peak memory."""

import tracemalloc
from pathlib import Path

from documind.streaming import stream_file_chunks
from documind.utils import timer

BIG_FILE = Path("big.txt")


def make_big_file(target_mb: int = 200) -> None:
    paragraph = "DocuMind streams text one paragraph at a time. " * 8 + "\n\n"
    repeats = target_mb * 1_000_000 // len(paragraph)
    with BIG_FILE.open("w", encoding="utf-8") as file:
        for _ in range(repeats):
            file.write(paragraph)


def main() -> None:
    if not BIG_FILE.exists():
        make_big_file()
    size_mb = BIG_FILE.stat().st_size / 1_000_000
    tracemalloc.start()
    with timer("streaming"):
        count = 0
        for _chunk in stream_file_chunks(BIG_FILE, max_chars=500, overlap=50):
            count += 1
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    peak_mb = peak / 1_000_000
    print(f"file: {size_mb:.0f} MB, chunks: {count:,}, peak memory: {peak_mb:.2f} MB")


if __name__ == "__main__":
    main()
