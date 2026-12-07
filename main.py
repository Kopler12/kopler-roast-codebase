#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast line about a messy codebase
to /output/entry.txt (or $ENTRY_OUTPUT when set, for local testing).
"""
import os

# The roast targets the repo we all know at 2am: one god-file utils.py
# that grew by accretion, a test suite of one file nobody runs, and a
# CI badge that has been red so long the team just calls it flaky.
LINE = (
    "This repo's 2,400-line utils.py imports itself, its only test is "
    "test_final_FINAL_v2 that nobody has ever run, and the red CI badge "
    "has been 'flaky' since 2023."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
