#!/usr/bin/env python3
"""Bathroom-mirror note entry: one warm, funny line.

The joke is a running household tally (day 214 of the toothpaste
cap) that lands on love and coffee, so it reads like a note a real
partner would actually stick on the mirror. Output goes to
entry.txt under MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

NOTE = (
    "Day 214 of the toothpaste cap being off: still love you, "
    "coffee's on — the cap and I have formed a support group."
)
MAX_CHARS = 140


def validate(text):
    """Reject anything over the character limit or not one line."""
    problems = []
    if not text or not text.strip():
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append("too long")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not one line")
    if "  " in text:
        problems.append("double space")
    if text != text.strip():
        problems.append("padded")
    if text.count("—") > 1:
        problems.append("more than one dash")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))
    return text


def destination():
    """Where the harness expects the entry file to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    line = validate(NOTE)
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
