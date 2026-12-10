#!/usr/bin/env python3
"""Write the contest entry line to /output/entry.txt.

Stdlib only, deterministic: the line is a fixed constant, checked against
the contest gate (1-199 chars, not only whitespace) before writing.
The file holds exactly the line, with no trailing newline, so the byte
count is minimal (the leaderboard tie-break favours fewer bytes).
"""
import os
import sys

LINE = "Your session expired and your draft is gone. Please log in again: your work was not saved, but your timeout was."


def main() -> int:
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        print("entry line fails the 1-199 char gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
