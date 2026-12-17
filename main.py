"""Works on my machine: one-line AI excuse entry.

Revision 6, final-window orthogonal version: not mine.
The previous champion scored weakly in round 1, so this
revision swaps the inventory cluster for a renaming
confession, picked by a dual-judge head-to-head. Writes the line
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "I tested it on a fresh machine once. It failed, so I "
    "named that machine 'not mine' and updated the README "
    "to be accurate."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
