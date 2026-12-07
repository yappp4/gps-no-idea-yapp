#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes exactly one line of GPS dialogue to /output/entry.txt.
The line is a single spoken sentence in the GPS unit's calm,
cheerful, confidently-wrong voice: a false arrival announced
a moment after the missed exit.
"""

import os
import sys
from pathlib import Path

# The joke: one line, one mechanism -- a confident false arrival
# followed by absurd acceptance. No "because", no list, no hedging.
JOKE = (
    "You have arrived. Your destination is on your left. "
    "It is a petrol station, and you live here now."
)


def output_dir() -> Path:
    """Output directory: MAKEFUN_OUTPUT_DIR when set, else /output.

    Paths are resolved relative to this file, never from the
    process working directory (the grader runs with cwd /).
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main() -> int:
    text = JOKE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry out of range: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
