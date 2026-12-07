"""
DocuMind's core data: documents, chunks and ingest jobs
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import (  # makes a random unique ID, the same as crypto.randomUUID() in Node
    UUID,
    uuid4,
)

from documind.chunker import chunk_text


def utc_now() -> datetime:  # exists bcz
    # dataclass default needs a fn to call for each new object
    """The current time in UTC (always store time in UTC)"""
    return datetime.now(UTC)


class JobStatus(StrEnum):  # a job can only one of these 4.
    # if any typos like dne is caught by mypy instead of silent bug
    """The only four states an ingest job can be in"""

    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"


@dataclass
class Document:
    """A file the user uploaded, after we've read its text."""

    title: str
    text: str
    source: str  # have no defaults, so we must pass them
    id: UUID = field(default_factory=uuid4)  # means call uuid for each new doc,
    # plain uuid = uuid4() would run once and give every doc the same Id -
    created_at: datetime = field(default_factory=utc_now)  # fill themselves in

    @property
    def word_count(self) -> int:
        """Worked out from the text every time, so it's never out of date."""
        return len(self.text.split())

    # to_chunks asks chunk_text for the pieces(plain strings),
    # then wraps each one in a chunk obj that remembers which doc it came from
    def to_chunks(self, max_chars: int = 500, overlap: int = 50) -> list["Chunk"]:
        """Cut this document into Chunk objects using Day 2's chunker."""
        pieces = chunk_text(self.text, max_chars=max_chars, overlap=overlap)
        chunks = []
        for position, piece in enumerate(pieces):
            chunks.append(Chunk(document_id=self.id, index=position, text=piece))
        return chunks


@dataclass(frozen=True)
class Chunk:
    """One piece of a document. Frozen: once made, it can't be changed."""

    document_id: UUID
    index: int
    text: str


@dataclass
class IngestJob:
    """Tracks the background work of processing one document."""

    document_id: UUID
    status: JobStatus = JobStatus.QUEUED
    error: str | None = None

    def start(self) -> None:
        self.status = JobStatus.RUNNING

    def finish(self) -> None:
        self.status = JobStatus.DONE

    def fail(self, message: str) -> None:
        self.status = JobStatus.FAILED
        self.error = message
