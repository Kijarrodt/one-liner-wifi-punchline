#!/usr/bin/env python3
"""Wi-Fi password punchline, in one line.

Writes the entry line to /output/entry.txt so the bounty runner can
read it back byte-for-byte.
"""

import os

def entry_text():
    """Return the one-line Wi-Fi punchline entry."""
    return (
        "Our Wi-Fi password is 'incorrect' \u2014 so when guests type the "
        "wrong one, the router helpfully confirms it."
    )


OUT_PATH = "/output/entry.txt"


def main():
    text = entry_text()
    if not text or len(text) > 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(OUT_PATH, 0o644)
    print(f"wrote {len(text)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
