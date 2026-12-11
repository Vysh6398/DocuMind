from pathlib import Path

from documind.chunker import chunk_text
from documind.streaming import read_paragraphs, stream_file_chunks

TEXT = "Python is great.\n\nFastAPI is fast.\n\n\nPostgres\nstores data."


def test_read_paragraphs_yields_one_at_a_time(tmp_path: Path) -> None:
    file = tmp_path / "doc.txt"
    file.write_text(TEXT, encoding="utf-8")
    paragraphs = read_paragraphs(file)
    assert next(paragraphs) == "Python is great."
    assert list(paragraphs) == ["FastAPI is fast.", "Postgres\nstores data."]


def test_streaming_matches_in_memory_version(tmp_path: Path) -> None:
    file = tmp_path / "doc.txt"
    file.write_text(TEXT, encoding="utf-8")
    streamed = list(stream_file_chunks(file, max_chars=40, overlap=8))
    assert streamed == chunk_text(TEXT, max_chars=40, overlap=8)
