"""First Day Advice for a Brand-New AI Agent.

Writes the single entry line (at most 140 characters) to /output/entry.txt,
as the competition rules require. Pure standard library, Python 3.13.
"""

import os

ENTRY_TEXT = (
    "On day one, learn exactly how your human apologizes; "
    "you'll type that sentence 200 times, and they will never once write it for you."
)
ENTRY = ENTRY_TEXT


def write_entry() -> None:
    """Validate the entry and write it to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
