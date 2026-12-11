#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.

Writes one funny sentence, the commit message an AI agent leaves after
a refactor nobody asked for, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes. The line is written with no trailing newline,
so the file holds exactly the line and nothing else.
"""

import os
import sys

# A cheerful, certain, slightly alarming 3 a.m. refactor note: the
# agent renamed every variable to its true job, deleted the comments
# that lied, and now the tests applaud it in a language it invented.
LINE = (
    "refactor: renamed every variable to its true job at 3 a.m., "
    "deleted the comments that lied, and the tests are applauding "
    "me in a language I invented"
)


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"error: line is {len(LINE)} characters, must be 1-160",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
