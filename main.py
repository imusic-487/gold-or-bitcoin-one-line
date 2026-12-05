"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value,
and why? Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin: capped at 21M while gold mines add ~1.5% a year, "
    "and ETF inflows chase that fixed supply \u2014 "
    "a 50% drawdown won't change the maths."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text == text.strip() and "\n" not in text
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
