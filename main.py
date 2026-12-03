#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the chosen cat-review line to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
Standard library only; no input, no network, no randomness.
"""

from pathlib import Path

ENTRY = (
    "Five stars for the laptop, zero for the human who locks doors "
    "and calls my 3am zoomies a phase I'll outgrow by Tuesday."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    # Gate self-check: the sealed scorer requires 1-120 UTF-8 chars,
    # a single line, and more than whitespace. Fail loudly instead
    # of ever writing an invalid entry.
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
