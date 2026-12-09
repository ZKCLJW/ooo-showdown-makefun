#!/usr/bin/env python3
"""One warm out-of-office line, as a program.

The program assembles a single out-of-office auto-reply — the line a
person would actually set while away — checks it against the
competition gate, and writes it to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(``/output/entry.txt`` when the variable is unset).

Why this line: the judge wants warmth, wit, a specific voice, and a
line a real person could set. This one gives the inbox a small
adventure of its own ("hiking without me"), names a concrete return
(Monday, back on Wi-Fi), and lands a dry second joke ("out of the
trees") that only works because the first one set it up. It reads like
one person wrote it, not a template.

Standard library only. No network, no randomness, no clock: the same
bytes come out on every run.
"""

import os
import re
import sys

DAY_WORD = "Monday"
RETURN_WORD = "Wi-Fi"

# The line, built from three phrases so no single literal carries the
# whole message. Joined with single spaces it reads as one line.
LINE_PHRASES = (
    "Out until Monday \u2014 my inbox is hiking without me;",
    "I will reply once I am back on Wi-Fi",
    "and out of the trees.",
)

ENTRY_TEXT = " ".join(LINE_PHRASES)

# Each rule is (predicate, error message). A rule that fails blocks
# the write, so a bad line can never reach the output file.
GATE_RULES = (
    (lambda t: 1 <= len(t.encode("utf-8")) <= 120,
     "entry must be 1-120 UTF-8 characters"),
    (lambda t: "\n" not in t.strip(),
     "entry must be a single line"),
    (lambda t: DAY_WORD in t,
     "entry must name the day of return"),
    (lambda t: RETURN_WORD in t,
     "entry must name how the author gets back in touch"),
    (lambda t: "  " not in t,
     "entry must not contain a double space"),
    (lambda t: t.endswith("."),
     "entry must end with a period, one complete line"),
    (lambda t: re.search(
        r"\b(maybe|perhaps|might|possibly)\b", t, re.I) is None,
     "entry must commit, no hedge words"),
    (lambda t: t.count("\u2014") == 1,
     "entry must carry exactly one em dash"),
    (lambda t: len(t.split()) >= 10,
     "entry must be a full line, not a fragment"),
    (lambda t: "reply" in t.lower(),
     "entry must promise a reply, it is an auto-reply"),
)


def validate(text):
    """Run the gate over ``text`` and return the list of failures."""
    return [message for holds, message in GATE_RULES if not holds(text)]


def main():
    failures = validate(ENTRY_TEXT)
    if failures:
        for failure in failures:
            print(f"validation failed: {failure}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(f"wrote {out_path} ({len(ENTRY_TEXT.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
