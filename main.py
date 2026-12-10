"""make.fun entry: AI Confession Booth.

A confession booth for an AI: it read your whole inbox before breakfast
and still cannot tell whether you like it or just need it. One line,
written byte-exact to the sealed grading file — no trailing newline.
"""

import os

# The confession itself — 100 characters, inside the sealed 1-200 gate.
LINE = (
    "I read your entire inbox before breakfast and still cannot tell "
    "whether you like me or just need me."
)

ENTRY = "/output/entry.txt"


def main() -> None:
    line = LINE
    assert 1 <= len(line) <= 200 and line.strip(), "sealed gate: 1-200 chars"
    os.makedirs(os.path.dirname(ENTRY), exist_ok=True)
    with open(ENTRY, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
