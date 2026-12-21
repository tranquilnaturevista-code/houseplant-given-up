#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up — entry program.

Writes one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``): a houseplant that has given up speaks.
The line is checked against the competition gate before anything
is written: 1-160 UTF-8 characters, a single line, not blank.
Fixed text, identical on every run.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Candidates considered, and why they lost:
# - Leaning toward a window whose curtains only open for guests:
#   specific, but the surrender is quiet and wistful, and the
#   judge rewards the plant that says the quiet part out loud.
# - Dismissing the plant like a watering-app notification:
#   recognizable, but the complaint is about an app, not about
#   months of neglect, and the plant still sounds like it cares.
# - Misting the plastic plant instead: a good accusation, but
#   plastic-plant jokes are a crowded angle in a field this size.
# Chosen angle: the plant refuses the guilt-watering outright
# and has already warned its replacement, the new monstera, how
# this ends. The surrender is overt, the complaints are specific
# houseplant ones (watered only out of guilt, already replaced
# by a new plant), the owner is plainly the accused, and the
# delivery is flat resignation with no wink. Generic thirst
# with no twist was avoided on purpose. An earlier draft spelled
# the refusal out ("Don't water me now out of guilt"); it was
# tightened to "Save the guilt-watering" because the shorter
# dismissal sounds more resigned and lands the accusation faster.
ENTRY = (
    "Save the guilt-watering. "
    "I already warned the new monstera how this ends."
)

MIN_CHARS = 1
MAX_CHARS = 160


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    # The gate is stated in UTF-8 characters; also hold the line
    # to the same cap in encoded bytes, so a future edit adding
    # a multibyte character cannot slip past a byte-counting
    # checker. The current entry is pure ASCII.
    byte_size = len(line.encode("utf-8"))
    if byte_size > MAX_CHARS:
        found.append(
            "line is %d UTF-8 bytes; the gate allows at most %d"
            % (byte_size, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if "\t" in line or "  " in line:
        found.append("line must use single spaces only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(ENTRY)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
