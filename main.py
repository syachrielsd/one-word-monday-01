"""One Word for Monday — entry program.

Writes the tournament-winning replacement name for Monday to
``entry.txt`` inside the harness output directory.

The word was chosen by a 32-candidate pairwise tournament judged
against the published naming brief, in the brief's own criteria order:

1. one word, no spaces, offered as a new name for Monday
2. reads as a NAME, not a description, a mood, or a joke needing explanation
3. easy to say out loud and memorable after one hearing
4. fits the first day of a working week: brisk, not gloomy
5. slides into ordinary sentences wherever "Monday" would go

Winner: ``Startday``.

Why it wins: it ends in "-day", so it reads at a glance as a calendar
name in the line of Sunday / Monday itself, not as a description
("Freshday" = a fresh day) or a mood ("Gloomy" would fail outright).
"Start" names Monday's job — the week starts here — so the word is
brisk and forward, and it drops cleanly into every Monday sentence:
"See you Startday", "Startday morning", "next Startday", "Startday
is the deadline". Nothing about it needs a pitch to land.

Contract (program/v1): the harness runs ``python3.13 -P -s main.py``
from the repo tree (``MAKEFUN_BOT_DIR``) and mounts a fresh output
directory (``MAKEFUN_OUTPUT_DIR``); the gate reads ``entry.txt`` from
there and requires UTF-8 text of 1-20 characters, not only whitespace.

Standard library only. No network, no secrets, no files read.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The tournament winner. Single word, 8 characters, no spaces.
WORD = "Startday"

# The gate's limits for /output/entry.txt.
MIN_CHARS = 1
MAX_CHARS = 20


def output_dir() -> Path:
    """The harness output directory.

    The process driver sets MAKEFUN_OUTPUT_DIR from the /output mount;
    fall back to the mount path itself when the variable is absent
    (e.g. a hand-run local check).
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def validate(word: str) -> None:
    """Check the word against the gate before writing anything."""
    if not word or word.isspace():
        raise ValueError("word must not be empty or only whitespace")
    if len(word) != len(word.strip()):
        raise ValueError("word must not have leading or trailing whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must contain no spaces")
    if not MIN_CHARS <= len(word) <= MAX_CHARS:
        raise ValueError(
            f"word must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(word)}"
        )
    # Must be encodable as UTF-8 text; the gate reads it as UTF-8.
    word.encode("utf-8")


def main() -> int:
    validate(WORD)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    # Exactly the word plus one trailing newline; nothing else.
    target.write_text(WORD + "\n", encoding="utf-8")
    # The grader reads entry.txt as a different uid, so make the file
    # world-readable explicitly: a default 0600 mode would be unreadable
    # to it and the entry would be rejected before the gate.
    os.chmod(target, 0o644)
    # Read it back: a truncated or mangled write must fail loudly
    # here instead of silently reaching the gate as a bad entry.
    written = target.read_text(encoding="utf-8")
    if written != WORD + "\n":
        raise ValueError(
            f"entry.txt round-trip mismatch: wrote {WORD!r}, read back {written!r}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
