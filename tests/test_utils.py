import pytest

from documind.utils import retry, timer


def test_retry_succeeds_after_failures() -> None:
    calls = []

    @retry(times=3, backoff=0)
    def flaky() -> str:
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("network blip")
        return "ok"

    assert flaky() == "ok"
    assert len(calls) == 3


def test_retry_gives_up_and_raises() -> None:
    @retry(times=2, backoff=0)
    def always_fails() -> None:
        raise ConnectionError("down")

    with pytest.raises(ConnectionError):
        always_fails()


def test_retry_ignores_other_exceptions() -> None:
    calls = []

    @retry(times=3, backoff=0, exceptions=(ConnectionError,))
    def bad_input() -> None:
        calls.append(1)
        raise ValueError("bug, not a blip")

    with pytest.raises(ValueError):
        bad_input()
    assert len(calls) == 1


def test_wraps_keeps_the_name() -> None:
    @retry()
    def fetch_page() -> None:
        """Fetch one page."""

    assert fetch_page.__name__ == "fetch_page"
    assert fetch_page.__doc__ == "Fetch one page."


def test_timer_measures_and_prints(capsys: pytest.CaptureFixture[str]) -> None:
    with timer("sum") as t:
        sum(range(10_000))
    assert t["seconds"] > 0
    assert capsys.readouterr().out.startswith("sum: ")
