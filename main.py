"""The Worst Sentence in a Code Review - make.fun entry.

Writes one line, the single worst sentence you could hear in a code
review, to the output text file.
"""

import os
from pathlib import Path

LINE = "The test you deleted was the only one that caught this bug, and it caught it again."

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters")
    out = OUTPUT_DIR / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
