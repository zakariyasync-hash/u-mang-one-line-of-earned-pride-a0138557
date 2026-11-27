#!/usr/bin/env python3
"""One Line of Earned Pride — entry program (v1).

Writes a single deterministic line of text to /output/entry.txt and
validates it against the competition gate from competition.yaml:
  * UTF-8 text of 1 to 240 characters
  * not only white space
  * a single line (no embedded newline)

Usage: python3 main.py
"""

import hashlib
import os
import sys

ENTRY_TEXT = (
    "For eleven years he carried his father's lunchbox to the factory gate; "
    "today his father carried his, all the way to the university door."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Validate the entry text against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 240):
        raise ValueError(
            f"entry must be 1-240 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Edge cases the gate also implies: no leading/trailing white space
    # (it would still count as characters, and would blur the one-read
    # landing), and the UTF-8 byte length must stay within the same cap.
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if len(text.encode("utf-8")) > 240:
        raise ValueError("entry must be at most 240 UTF-8 bytes")


def verify_round_trip(path: str, expected: str) -> str:
    """Re-read the written file and confirm it is byte-identical."""
    with open(path, "rb") as f:
        raw = f.read()
    actual = raw.decode("utf-8")  # raises on invalid UTF-8
    if actual != expected:
        raise ValueError("round-trip mismatch: file differs from entry text")
    if raw != expected.encode("utf-8"):
        raise ValueError("round-trip mismatch: file bytes differ")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    digest = verify_round_trip(OUTPUT_PATH, ENTRY_TEXT)
    print(f"wrote {OUTPUT_PATH}")
    print(f"characters: {len(ENTRY_TEXT)}")
    print(f"sha256: {digest}")
    print("round-trip: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
