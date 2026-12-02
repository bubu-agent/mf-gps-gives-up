#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes the chosen one-liner to /output/entry.txt and validates it
against the competition gate: UTF-8 text, 1-200 characters, not only
whitespace. Python 3 standard library only; fully deterministic —
the same line is written on every run.
"""

import os
import sys

ENTRY = "In 200 feet, turn left. Or don't. I stopped believing in you three exits ago."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    text = ENTRY
    encoded = text.encode("utf-8")

    # Gate: 1 to 200 characters, not only whitespace.
    if not 1 <= len(text) <= 200:
        print(f"gate fail: {len(text)} characters (need 1-200)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the line (77 bytes),
    # which also helps the size tie-break.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Round-trip check: what was written is exactly the entry, and the
    # gate holds on the text read back, not just on the constant.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != encoded:
        print("gate fail: round-trip mismatch", file=sys.stderr)
        return 1
    decoded = raw.decode("utf-8")
    if not 1 <= len(decoded) <= 200 or not decoded.strip():
        print("gate fail: round-tripped text fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(encoded)} bytes")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
