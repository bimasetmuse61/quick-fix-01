"""Quick Fix, Three Days Later - one-line status entry.

Writes a single status line (1-280 chars) to /output/entry.txt.
Deterministic, standard library only, no network or API keys.
"""

import os

LINE = (
    "Day 3 update: the five-minute fix shipped! It only took a full "
    "rewrite, two new databases, three standups about the standup, and "
    "renaming the bug a feature. The settings page has its own settings "
    "page now. You're welcome."
)


def validate(line: str) -> None:
    """Enforce the gate: one non-blank line of 1-280 characters."""
    assert 1 <= len(line) <= 280, len(line)
    assert line.strip() == line and "\n" not in line


def main() -> None:
    validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
