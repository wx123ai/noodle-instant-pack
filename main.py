#!/usr/bin/env python3
"""Write one vivid sentence: the single best upgrade for instant noodles.

Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

ENTRY = (
    "Melt a spoonful of chili-crisp butter into the broth and the noodles "
    "turn glossy, smoky and rich, like a ramen-shop bowl built from a "
    "fifty-cent packet."
)


def main():
    if not 1 <= len(ENTRY) <= 180 or "\n" in ENTRY:
        raise SystemExit("entry must be one line of 1-180 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify at byte level: what landed on disk must be
    # byte-identical to the entry, so a partial or corrupted write
    # fails loudly instead of silently shipping a wrong line.
    if target.read_bytes() != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
