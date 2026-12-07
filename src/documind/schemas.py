"""Shapes of data that cross the API boundary (validated with Pydantic)."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, field_validator

from documind.models import Document


class DocumentIn(BaseModel):
    """What a client sends to create a document. Never trust it: validate."""

    title: str = Field(min_length=1, max_length=200)  # sets limits that pydantic checks
    text: str = Field(min_length=1)

    @field_validator("title")  # adds our own rule.
    # Pydantic calls this function with incoming title and
    # whatever is returned becomes the stored value.
    @classmethod
    def title_not_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("title must not be blank")
        return cleaned


class DocumentOut(BaseModel):
    """What we send back. Only safe, useful fields; no full text."""

    id: UUID
    title: str
    word_count: int
    created_at: datetime

    @classmethod
    def from_document(cls, doc: Document) -> "DocumentOut":
        return cls(
            id=doc.id,
            title=doc.title,
            word_count=doc.word_count,
            created_at=doc.created_at,
        )


#  DocumentIn guards what comes in; DocumentOut controls what goes out;
# the dataclasses in between are trusted. That is today's “done when” answer in action
