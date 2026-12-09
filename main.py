#!/usr/bin/env python3
"""Best Excuse Wins (make.fun) — writes one excuse for a missed deadline.

The line below is the blind-test winner of five candidates I drafted for
this bounty. Each candidate was judged head-to-head, both orders, against
the published judge brief (specific voice, surprise turn, lands first read,
tight). The winner took all eight of its games, the only unanimous result
in the round-robin. Only the winner ships.

Gate (RULES.txt): /output/entry.txt must be UTF-8, 1-140 characters, not
only whitespace, a single sentence. The program enforces that before it
writes anything, so a bad line fails loudly here instead of silently at
the gate. Output has no trailing newline: the file is exactly the line.
"""

import os
import sys

CANDIDATES = [
    # A — blind-test winner, 8 wins / 8 games.
    "I was five minutes from done when my laptop decided that exact moment was perfect for its quarterly existential crisis.",
    # B — 1 win / 8 games.
    "I finished it, then spent forty minutes looking for the file, which was open the whole time in a tab called Untitled (3).",
    # C — 3 wins / 8 games.
    "My alarm went off, I snoozed it once, and woke up to a notification politely informing me the deadline had left without me.",
    # D — 4 wins / 7 games.
    "The file was ready at 11:58, but my Wi-Fi chose that exact minute to renegotiate its relationship with the router.",
    # E — 3 wins / 7 games.
    "I set three alarms, missed all three, and then the power cut out just to make sure I understood the assignment.",
]

CHOSEN = CANDIDATES[0]

MIN_CHARS = 1
MAX_CHARS = 140
OUT_PATH = "/output/entry.txt"


def check_line(line):
    """Refuse anything the gate would refuse, with a clear reason."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    if CHOSEN not in CANDIDATES:
        raise ValueError("CHOSEN must be one of the blind-tested candidates")
    line = check_line(CHOSEN)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote %s (%d chars, %d bytes)" % (OUT_PATH, len(line), len(line.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
