"""Read files from disk and turn them into Document objects."""

from pathlib import Path  # pythons file path obj like Node path module
from typing import Protocol

from documind.models import Document


class Loader(Protocol):  # the contract that every loader must
    # have load(path) method returning a doc
    """Anything with a `load(path) -> Document` method counts as a Loader."""

    def load(self, path: Path) -> Document: ...


class TextLoader:
    """Plain .txt files: the title is the file name without its extension."""

    def load(self, path: Path) -> Document:
        text = path.read_text(encoding="utf-8")  # reads the whole file
        return Document(title=path.stem, text=text, source=str(path))


class MarkdownLoader:
    """Markdown files: the title is the first '# ' heading, if there is one."""

    def load(self, path: Path) -> Document:
        text = path.read_text(encoding="utf-8")
        title = path.stem  # file name without extension
        for line in text.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        return Document(title=title, text=text, source=str(path))


#  Contract: a file guide.md containing "Intro line\n# Python Basics\nBody" →
# a Document whose title is "Python Basics".


def pick_loader(path: Path) -> Loader:
    """Choose a loader from the file extension."""
    if path.suffix == ".md":  # extension
        return MarkdownLoader()
    if path.suffix == ".txt":
        return TextLoader()
    raise ValueError(f"Unsupported file type: {path.suffix}")
