"""Status update from an agent whose tiny patch became a saga.

The whole deliverable is one cheerful line, saved as UTF-8 text.
Everything here is deterministic and uses only the standard library.
"""

import os
from pathlib import Path

# The joke: promised minutes, delivered days, still proud of it.
STATUS = (
    "Day 3 update: the five-minute fix shipped! It only took a full "
    "rewrite, two new databases, three standups about the standup, and "
    "renaming the bug a feature. The settings page has its own settings "
    "page now. You're welcome."
)

MAX_CHARS = 280


def check_status(text):
    """Reject anything the gate would reject, before writing a byte."""
    if not text.strip():
        raise ValueError("status must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"status is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("status must stay on a single line")
    return text


def destination():
    """Prefer the grader's /output folder, fall back to the cwd."""
    preferred = Path("/output")
    if preferred.is_dir() or os.access("/", os.W_OK):
        return preferred / "entry.txt"
    return Path.cwd() / "entry.txt"


def save(text):
    target = destination()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


def run():
    line = check_status(STATUS)
    save(line)
    print(line)
    print(f"[{len(line)}/{MAX_CHARS} characters]")


if __name__ == "__main__":
    run()
