import pytest
from pydantic import ValidationError

from documind.models import Document
from documind.schemas import DocumentIn, DocumentOut


def test_document_in_strips_title() -> None:
    assert DocumentIn(title="  Notes  ", text="hi").title == "Notes"


@pytest.mark.parametrize("title", ["", "   "])
def test_document_in_rejects_blank_title(title: str) -> None:
    with pytest.raises(ValidationError):
        DocumentIn(title=title, text="hi")


def test_document_out_from_document() -> None:
    doc = Document(title="T", text="a b c d", source="t.txt")
    out = DocumentOut.from_document(doc)
    assert out.word_count == 4
    assert out.model_dump()["title"] == "T"
    assert "text" not in out.model_dump()
