#!/usr/bin/env python3
"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes a single one-line excuse (140 characters or fewer) to
/output/entry.txt. The line is the excuse a developer blurts out in the
first second after deleting the production database.
"""

import os

ENTRY = "On the bright side, the GDPR deletion request from 2019 is finally fully honored."

MAX_CHARS = 140


def main():
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("entry must be a single line with no control characters")
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip check: what landed on disk must be byte-identical to the
    # intended entry, valid UTF-8, and inside the length limit.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != text:
        raise SystemExit("written entry.txt does not match the intended entry")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("written entry is outside the 1-140 character gate")
    if len(raw) != len(text.encode("utf-8")):
        raise SystemExit("written entry.txt byte length mismatch")
    print("entry (%d chars, %d bytes): %s" % (len(text), len(raw), text))


if __name__ == "__main__":
    main()
