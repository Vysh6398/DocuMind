from pathlib import Path

import pytest

from documind.loaders import MarkdownLoader, TextLoader, pick_loader


def test_text_loader_uses_file_name_as_title(tmp_path: Path) -> None:
    file = tmp_path / "meeting-notes.txt"
    file.write_text("Hello there", encoding="utf-8")
    doc = TextLoader().load(file)
    assert doc.title == "meeting-notes"
    assert doc.text == "Hello there"


def test_markdown_loader_uses_first_heading(tmp_path: Path) -> None:
    file = tmp_path / "guide.md"
    file.write_text("Intro line\n# Python Basics\nBody", encoding="utf-8")
    assert MarkdownLoader().load(file).title == "Python Basics"


def test_pick_loader() -> None:
    assert isinstance(pick_loader(Path("a.md")), MarkdownLoader)
    assert isinstance(pick_loader(Path("a.txt")), TextLoader)
    with pytest.raises(ValueError):
        pick_loader(Path("a.pdf"))
