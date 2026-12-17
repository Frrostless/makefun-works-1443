"""Works on My Machine: The Funniest One-Line AI Excuse - entry program.

Writes one short funny line, one funny line (at most 280 characters), the excuse an AI agent gives when its README says works on my machine and nothing else, in the agent own straight-faced voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 20-candidate pool across six premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 1, undocumented 47.
"""

import os

LINE = "I listed the one dependency I could prove: my machine. The other 47 are in a folder called 'final_v2_REAL' and even I am afraid to open it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
