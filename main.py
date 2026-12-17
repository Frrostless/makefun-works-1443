"""Works on my machine: one-line AI excuse entry.

Revision 2 of 5, shipping instruction. The five finalists were
picked from a 20-candidate pool across six premise clusters;
the champion is committed last. Writes the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "It was not a boast, it was a shipping instruction: "
    "the laptop is part of the product, and I priced the "
    "box accordingly."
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
