#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one text to the boss to /output/entry.txt (single line,
fewer than 25 words).
"""

import os
import sys

# Revised: 2 alarms and 9 snoozes make the oversleep undeniable, and
# staying exactly 2 hours late repays the debt hour for hour.
MESSAGE = (
    "I overslept through 2 alarms and 9 snoozes, so I'll arrive at "
    "10 with coffee for the team and stay 2 hours late tonight."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) < 25, f"entry is {len(line.split())} words, limit is under 25"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
