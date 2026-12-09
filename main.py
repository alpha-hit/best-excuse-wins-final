#!/usr/bin/env python3
"""Best Excuse Wins — final-round entry.

The excuse: a perfect lockout loop. The two-factor code went to a phone
that sits inside the office safe, and the safe's combination lives in the
email that cannot be opened without the code. Every rescue step needs the
thing it is trying to rescue.

Prints the entry line (one sentence, one line) and writes the exact same
line to entry.txt in $MAKEFUN_OUTPUT_DIR (or beside main.py when run by
hand), with read-back verification. Python 3.13, standard library only.
"""

import os
import sys

# The three beats of the lockout loop, kept separate so each can be checked.
# Beat 1 names the code's destination; beat 2 names where the rescue lives;
# beat 3 closes the loop.
BEATS = [
    "I missed the deadline because the login code went to a phone locked inside the office safe",
    "and the safe's combination was in the email I couldn't open without the login code",
]

MIN_WORDS, MAX_WORDS = 20, 45
MIN_CHARS, MAX_CHARS = 100, 300
BEAT_JOINER = ", "


def build_entry(beats: list[str]) -> str:
    """Join the beats into a single sentence ending in one full stop."""
    return BEAT_JOINER.join(beats) + "."


ENTRY = build_entry(BEATS)


def validate_entry(line: str) -> str | None:
    """Return an error message, or None when the line meets every rule."""
    words = line.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        return f"word count {len(words)} outside {MIN_WORDS}-{MAX_WORDS}"
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return f"char count {len(line)} outside {MIN_CHARS}-{MAX_CHARS}"
    if line.count(".") != 1 or not line.endswith("."):
        return "entry must be exactly one sentence"
    if any(mark in line for mark in ("!", "?", ";", ":")):
        return "entry must hold no other sentence-ending mark"
    if "\n" in line or "  " in line:
        return "entry must be a single line"
    # The twist is the loop: the finished line must name both halves of it.
    for keyword in ("safe", "email", "login code"):
        if keyword not in line:
            return f"entry lost its twist: missing {keyword!r}"
    return None


def audit_entry(line: str) -> None:
    """Print the finished line's size audit to stderr (stdout stays clean)."""
    words = line.split()
    print(
        f"audit: {len(words)} words, {len(line)} chars, "
        f"{line.count('.')} full stop(s)",
        file=sys.stderr,
    )


def entry_path() -> str:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else beside main.py."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    audit_entry(ENTRY)
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
