#!/usr/bin/env python3
"""Write one line: the funniest excuse for forgetting a birthday.

The program writes exactly one line of text (max 200 characters) to
<output_dir>/entry.txt, where <output_dir> is $MAKEFUN_OUTPUT_DIR
(the grader mounts it at /output). Deterministic: the same fixed line
on every run, no randomness, no clock, no network, no input files.
"""

import os

LINE = (
    "I bought your present in January, wrapped it beautifully, and then "
    "spent eleven months walking past it wondering whose it could possibly be for."
)


def main() -> None:
    # Gate self-check (mirrors the sealed gate): 1-200 chars, one line,
    # not only whitespace. Fail loudly instead of shipping a bad entry.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
