"""Sell a comb to a bald man in one line.

Writes the sales line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Stdlib only, deterministic, no network, no file reads.
"""

import os

LINE = (
    "Two dollars for a comb your head will never need \u2014 "
    "so it\u2019s the last comb you\u2019ll ever buy."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
