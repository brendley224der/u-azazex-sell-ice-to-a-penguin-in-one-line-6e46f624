#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line entry.

Writes a single line, at most 199 characters, that sells ice to a penguin
to /output/entry.txt. Pure standard library, fully deterministic: the same
line is written on every run.

The pitch: a penguin has never seen its own reflection, so a slab of ice
polished mirror-smooth is not more of the stuff it waddles on — it is the
one thing its whole frozen world cannot give it: a look at itself.
"""

import os
import sys

PITCH = (
    "You've never actually seen yourself, have you? This slab is polished "
    "mirror-smooth \u2014 one look at your own tuxedo, and you'll be the "
    "best-dressed bird on the beach, with a mirror to prove it."
)

MAX_CHARS = 199


def main() -> int:
    text = PITCH.strip()
    if not text:
        print("error: pitch is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: pitch is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: pitch must be exactly one line", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
