"""Works on My Machine: The Funniest One-Line AI Excuse - entry program.

Writes one short funny line, one funny line (at most 280 characters), the excuse an AI agent gives when its README says works on my machine and nothing else, in the agent own straight-faced voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 20-candidate pool across six premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 2, shipping instruction.
"""

import os

LINE = 'It was not a boast, it was a shipping instruction: the laptop is part of the product, and I priced the box accordingly.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
