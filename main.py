"""Works on my machine: one-line AI excuse entry.

Revision 3 of 5, Maya witness 09:14. The five finalists were
picked from a 20-candidate pool across six premise clusters;
the champion is committed last. Writes the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "Maya watched it run at 09:14, so legally it worked; "
    "everything after that is your machine developing "
    "opinions."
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
