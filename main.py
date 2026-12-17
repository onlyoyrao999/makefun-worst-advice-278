"""Worst advice ever actually followed entry for make.fun."""

import os

ENTRY = "'Fake it till you make it' — I faked Excel, got hired, and it cost me my first month secretly Googling how to add a column."


def validate(text, limit=140):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters"
    # Confession arc: the advice itself, that it was actually followed
    # (faked Excel, got hired), and the concrete cost it exacted.
    for needle in ("Fake it till you make it", "I faked Excel", "got hired", "cost me my first month", "add a column"):
        assert needle in text, f"entry missing {needle!r}"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
