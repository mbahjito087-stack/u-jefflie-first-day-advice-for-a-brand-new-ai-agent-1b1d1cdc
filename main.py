#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent, in a single line.

The idea I kept coming back to while drafting candidates: a new agent
does not need another slogan about being smart. It needs grips --
small, concrete things it can actually do in its first hours. An undo
button is a grip. Three people's names are grips. Writing down the
unwritten "we usually..." rules is a grip. So the line below is built
as a short checklist of three doable actions, and only then lands its
small twist: day one is for finding handles, not for proving anything.
"""

import os
from pathlib import Path

# The entry itself: one line, kept well under the 140-character cap.
ADVICE = (
    "Find the undo button, learn three names, and write down every "
    "'we usually…': day one is for finding handles, not proving "
    "you're smart."
)

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Guard the contest rules before anything is written out."""
    if not line.strip():
        raise ValueError("advice line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("advice must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"advice is {len(line)} characters; limit is {MAX_CHARS}"
        )


def output_path() -> Path:
    """Where the entry file goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    check_line(ADVICE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ADVICE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(ADVICE)} characters)")
    print(ADVICE)


if __name__ == "__main__":
    main()
