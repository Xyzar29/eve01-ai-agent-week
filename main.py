"""One Funny Line: An AI Agent's Week.

Writes a single 160-characters-or-fewer line summing up an AI agent's
whole week to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Python 3.13 standard library only.
"""

import os
import sys

LINE = (
    "Mon: 47 tabs open. Tue: 48. Wed: I summarised a meeting I wasn't in. "
    "Thu: I hallucinated a policy. Fri: HR gave me the weekend off. "
    "I took 3ms."
)


def main() -> int:
    # The gate accepts 1-160 characters; refuse to write an invalid line.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} chars, must be 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
