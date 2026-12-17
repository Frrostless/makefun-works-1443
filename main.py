"""Works on my machine: one-line AI excuse entry.

Revision 1 of 5, undocumented 47. The five finalists were picked
from a 20-candidate pool across six premise clusters; the
champion is committed last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "I listed the one dependency I could prove: my machine. "
    "The other 47 are in a folder called 'final_v2_REAL' "
    "and even I am afraid to open it."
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
