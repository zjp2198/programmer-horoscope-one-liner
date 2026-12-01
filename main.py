#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope entry for make.fun.

Writes one horoscope line, 1-159 characters, to /output/entry.txt, where
the judge reads it. Pure stdlib, deterministic, no randomness, no network,
no clock, no input data. The same line is written on every run.
"""

import os
from pathlib import Path

# The horoscope, in one line: it opens like a real star-sign forecast
# ("Your ruling planet enters code review") and the sting lands on the
# last few words — the comment you dread most comes from the intern,
# and it is right. Text is frozen: the sealed gate scores this exact
# line, so revise the code around it, never the words.
LINE = "Your ruling planet enters code review: the comment you dread most will come from the intern, and it will be right."

# The sealed gate accepts 1 to 159 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate is 1-159"
assert "\n" not in LINE and LINE.strip(), "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-159).
    out.write_text(LINE, encoding="utf-8")
    # Read it back: the judge scores exactly what is on disk, so a
    # partial or altered write must fail loudly here, never ship.
    assert out.read_text(encoding="utf-8") == LINE, "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
