"""Tiny text helpers. Real documind logic arrives in later weeks
docstring -"""

""" - documentation that help() shows like JSDoc comment
"""


def slugify(title: str) -> str:
    # function def with argument title should be a str using typehints,
    # -> str means it returns a str. mypy checks these type hints.
    # Indentation is syntax in python.
    """Turn a title like 'Hello World!' into a URL-friendly 'hello-world'."""
    cleaned = ""
    for ch in title.lower():
        if ch.isalnum():  # is True for letters and digits
            cleaned += ch
        else:
            cleaned += " "
    words = cleaned.split()
    return "-".join(words)


print(slugify("Vyshnavi Backend Dev @ gmail &#"))
