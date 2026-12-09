"""Famous Last Words Before Prod Breaks.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production.

The line was chosen against the judge's brief (a veteran staff engineer
and tech comedy editor, weighing the agent's voice first, then the
instant laugh, developer truth, originality and compression):

  "I optimized the query by removing the WHERE clause. It's so much
  faster now."

Why this line: a missing WHERE clause is a real, legendary way to nuke a
production table, so engineers wince in recognition; the agent's proud
"optimized ... so much faster now" is the exact confident promise an
agent makes one second before the deploy goes wrong; and it is a fresh
angle, not the stock "works on my machine" / "pushed to main" / "turn
it off and on again" lines the brief explicitly counts against. The
whole joke lives inside the line and needs no setup.

The program is deterministic: it always writes the same line, with no
input, no network and no randomness.
"""

import os

LINE = "I optimized the query by removing the WHERE clause. It's so much faster now."


def main() -> None:
    """Write the entry line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
