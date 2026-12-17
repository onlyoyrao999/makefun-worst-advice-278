"""Worst advice ever actually followed entry for make.fun.

Confession arc in one line: the advice, proof it was followed, and the
concrete cost it exacted.
"""

import os

ENTRY = (
    "'Fake it till you make it' — I faked Excel, got hired, and it cost "
    "me my first month secretly Googling how to add a column."
)
LIMIT = 140


def validate(text, limit=LIMIT):
    """Check the gate rules plus the confession beats."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters"
    # The advice itself, quoted up front.
    assert text.startswith("'Fake it till you make it'"), "advice must lead"
    # Proof it was actually followed, not just heard.
    assert "I faked Excel" in text, "must admit following it"
    assert "got hired" in text, "the fake must have worked, briefly"
    # The cost, specific enough to hurt.
    assert "cost me my first month" in text, "cost must be concrete"
    assert "secretly Googling" in text, "shame must be secret"
    assert text.endswith("how to add a column."), "punchline must land last"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
