#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — entry program.

Writes one horoscope line to /output/entry.txt (or $ENTRY_OUTPUT when set,
for local testing). The line is fixed: this program is deterministic by
design — no randomness, no network, no clock, no input. It validates the
competition gate itself before writing: the text must be UTF-8, 1 to 159
characters, a single line, and not only whitespace. After writing it reads
the file back and requires it to be byte-identical to the validated line,
so a truncated write or an added trailing newline is caught, not shipped.

The line (130 characters, 132 bytes in UTF-8):

    Pisces: your horoscope predicts eleven lucky days this week — there are
    ten, and the eleventh is the off-by-one error you shipped.

Why this line: a horoscope that miscounts its own lucky days is the joke
enacting itself — the forecast promises eleven, delivers ten, and the
missing day turns out to be the programmer's own off-by-one error. It reads
like a real star-sign forecast until the last few words, stays in second
person, and lands on a truth every developer recognises without naming any
of the stock jokes (no 404, no coffee, no "works on my machine").
"""

import os
import sys

LINE = (
    "Pisces: your horoscope predicts eleven lucky days this week \u2014 "
    "there are ten, and the eleventh is the off-by-one error you shipped."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 159


def validate(text: str) -> None:
    """Enforce the competition gate: 1-159 chars, single line, non-blank."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back what was written: the file must be byte-identical to the
    # validated line, with no trailing newline added by the writer.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written file does not match the validated line")
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
