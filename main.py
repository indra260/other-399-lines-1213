"""Excuse for a 400-line config file that prints hello world.

Writes the entry line to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic: same bytes on every run.
"""

import os

LINE = (
    "Printing 'hello world' took one line; the other 399 are so the "
    "next agent knows exactly which of us to blame when it stops."
)


MAX_CHARS = 300  # sealed gate: /output/entry.txt is 1-300 UTF-8 chars


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    assert "hello world" in line and "399" in line, "stay on the config file"


def main() -> None:
    check(LINE)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
