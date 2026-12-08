#!/usr/bin/env python3
"""make.fun entry: One Line, Anyone — Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt (UTF-8, one line, 1-120 characters).
Python standard library only.
"""

import os

LINE = "Put your shoes by the door tonight, so tomorrow starts before the doubt wakes up."
# One concrete scene (shoes by the door), one action for tonight, second person —
# the advice works the same day instead of asking for a fresh start in the abstract.


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
