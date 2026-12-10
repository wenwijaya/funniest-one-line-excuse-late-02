#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (make.fun program/v1).

Writes a single one-line excuse to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when it is set).
"""

import os
import sys


EXCUSE = (
    "My smart fridge locked the kitchen until I apologized for eating "
    "the last yogurt — and honestly, it had a point."
)


def main() -> int:
    excuse = " ".join(EXCUSE.split())
    if not excuse or len(excuse) > 200:
        print("excuse is not one line of 1-200 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        try:
            os.makedirs(out_dir, mode=0o755, exist_ok=True)
        except OSError:
            out_dir = "output"
            os.makedirs(out_dir, mode=0o755, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(excuse + "\n")
    os.chmod(path, 0o644)
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
