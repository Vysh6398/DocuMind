import pytest

from documind.chunker import chunk_text, split_long_paragraph


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", []),
        ("   \n\n   ", []),
        ("One short paragraph.", ["One short paragraph."]),
        ("Para A.\n\nPara B.", ["Para A.\n\nPara B."]),
    ],
)
def test_small_inputs(text: str, expected: list[str]) -> None:
    assert chunk_text(text, max_chars=100, overlap=10) == expected


def test_overlap_skipped_when_it_would_not_fit() -> None:
    text = "aaaa bbbb\n\ncccc dddd"
    chunks = chunk_text(text, max_chars=12, overlap=4)
    assert chunks == ["aaaa bbbb", "cccc dddd"]


def test_overlap_carried_when_it_fits() -> None:
    text = "aaaa\n\nbbbbbbbb"
    assert chunk_text(text, max_chars=13, overlap=2) == ["aaaa", "aa\n\nbbbbbbbb"]


@pytest.mark.parametrize(
    ("size", "overlap", "expected"),
    [
        (4, 1, ["0123", "3456", "6789"]),
        (5, 0, ["01234", "56789"]),
        (10, 2, ["0123456789"]),
    ],
)
def test_split_long_paragraph(size: int, overlap: int, expected: list[str]) -> None:
    assert split_long_paragraph("0123456789", size=size, overlap=overlap) == expected


def test_no_chunk_exceeds_max_chars() -> None:
    text = "\n\n".join(["word " * 30] * 5)
    assert all(len(c) <= 60 for c in chunk_text(text, max_chars=60, overlap=10))


@pytest.mark.parametrize(("max_chars", "overlap"), [(0, 0), (10, 10), (10, -1)])
def test_bad_settings_raise(max_chars: int, overlap: int) -> None:
    with pytest.raises(ValueError):
        chunk_text("hello", max_chars=max_chars, overlap=overlap)
