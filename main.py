#!/usr/bin/env python3
"""Santa's backup reindeer, named in one line.

The whole entry is the line below: a name nobody else would pick
(Auntie Freeze, for the antifreeze she is named after), the exact
condition that gets her called up, and the two things she carries.
It is written to /output/entry.txt, where the scorer reads it.
"""

from pathlib import Path

MAX_CHARS = 160
OUTPUT = Path("/output/entry.txt")

LINE = (
    "Meet Auntie Freeze, Santa's backup reindeer: 43 Christmases on "
    "standby, called when Rudolph's nose ices over, jumper "
    "cables in one hoof, soup in the other."
)


def validate(line: str) -> str:
    """Return the line if it is a single line within the cap."""
    if not line.strip():
        raise ValueError("the line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
