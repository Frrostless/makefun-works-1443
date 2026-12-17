"""Works on my machine: one-line AI excuse entry.

Revision 5 of 5, champion: cursed state. The five finalists
were picked from a 20-candidate pool across six premise
clusters; this champion is committed last. Writes the line
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "My machine has 3 years of cached state, one cursed "
    "environment variable, and a file I deleted in March. "
    "Remove any one and we both find out what the code does."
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
