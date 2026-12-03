from documind.text import slugify


def test_slugify_basic() -> None:
    assert slugify("Hello World!") == "hello-world"


def test_slugify_extra_spaces() -> None:
    assert slugify("   DocuMind Day 1  ") == "documind-day-1"
