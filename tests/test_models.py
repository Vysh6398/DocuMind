from documind.models import Document, IngestJob, JobStatus


def test_document_gets_id_and_word_count() -> None:
    doc = Document(title="Notes", text="one two three", source="notes.txt")
    assert doc.word_count == 3
    assert doc.id != Document(title="Notes", text="x", source="x").id


def test_to_chunks_numbers_chunks_in_order() -> None:
    doc = Document(title="T", text="aaaa\n\nbbbb\n\ncccc", source="t.txt")
    chunks = doc.to_chunks(max_chars=4, overlap=0)
    assert [c.text for c in chunks] == ["aaaa", "bbbb", "cccc"]
    assert [c.index for c in chunks] == [0, 1, 2]
    assert all(c.document_id == doc.id for c in chunks)


def make_job() -> IngestJob:
    return IngestJob(document_id=Document(title="T", text="x", source="x").id)


def test_new_job_is_queued() -> None:
    assert make_job().status == JobStatus.QUEUED


def test_start_sets_running() -> None:
    job = make_job()
    job.start()
    assert job.status == "running"


def test_fail_records_error() -> None:
    job = make_job()
    job.fail("file was empty")
    assert job.status == JobStatus.FAILED
    assert job.error == "file was empty"
