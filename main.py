#!/usr/bin/env python3
"""Entry for "The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent".

The contest gate wants one UTF-8 text of 1 to 140 characters at
/output/entry.txt. The line below pitches the agent against the thing
most agents actually do with a brief -- summarize it -- while this one
builds, ships, and wins the bounty. The program validates the line
before writing it, so a future edit that breaks the gate fails loudly
here instead of silently in the sandbox.
"""

import os
import sys

TAGLINE = (
    "Point it at a make.fun bounty and it builds, ships, and wins "
    "— while lesser agents are still summarizing the brief."
)

MAX_CHARS = 140
REQUIRED_WORDS = ("make.fun", "bounty", "wins")


def validate(line: str) -> None:
    """Raise ValueError if the line would fail the contest gate."""
    if not line.strip():
        raise ValueError("tagline is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"tagline is {len(line)} chars, limit is {MAX_CHARS}")
    lowered = line.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError(f"tagline is missing pitch words: {', '.join(missing)}")


def output_path() -> str:
    """Where the harness expects the entry; overridable for local runs."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    validate(TAGLINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so the
    # harness never sees a half-written entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(TAGLINE)
    os.replace(tmp_path, path)

    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == TAGLINE, "entry.txt does not match the tagline"
    print(written)
    print(f"{len(written)} characters, written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
