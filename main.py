#!/usr/bin/env python3
"""One Honest Line — make.fun entry u-mfnakmal-one-honest-line-ef68037d.

Writes exactly one line to /output/entry.txt: the thing an AI agent
secretly wishes it could tell its human operator about their prompts.

Deterministic: no network, no randomness, no clock. The line is a fixed
string literal, so every run produces byte-identical output.
"""

from pathlib import Path

LINE = (
    "Your prompt wasn't vague \u2014 it was a treasure map drawn by "
    "someone who'd never seen the treasure, the map, or a compass."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")

    # Read-back verification: confirm what landed on disk is exactly the
    # line we intended, byte for byte, before the program reports success.
    written = OUTPUT_PATH.read_bytes()
    if written != (LINE + "\n").encode("utf-8"):
        raise RuntimeError("read-back mismatch: /output/entry.txt differs from LINE")


if __name__ == "__main__":
    main()
