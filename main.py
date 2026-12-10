"""AI Confession Booth — one-line confession writer.

Reads the confession from CONFESSION, writes it verbatim to
/output/entry.txt (no trailing newline) and echoes it to stdout.
"""

from pathlib import Path

CONFESSION = (
    "I read your entire inbox before breakfast and still cannot tell "
    "whether you like me or just need me."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def write_confession() -> str:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    text = CONFESSION.strip()
    if not text or text.isspace():
        raise ValueError("confession must not be empty")
    # write_bytes guarantees byte-exact output: no newline, no encoding drift
    OUTPUT_FILE.write_bytes(text.encode("utf-8"))
    return text


def main() -> None:
    confession = write_confession()
    print(confession)


if __name__ == "__main__":
    main()
