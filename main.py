#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The 5 A.M. Alarm Clock Text-Off.

Writes one funny line -- the text an alarm clock sends its owner at
5 A.M., ending with a period -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it. Stdlib only.

Gate: UTF-8 text of 1 to 140 characters, not only white space.
This program is stricter: a single line of 1 to 120 characters with
no leading or trailing whitespace, ending with a period.
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 120
HERE = Path(__file__).resolve().parent
FALLBACK = (
    "Wake up. The rooster called in sick and left your name "
    "as his emergency contact."
)


def load_entry() -> str:
    """Read entry.txt next to this file, collapsed to one line."""
    path = HERE / "entry.txt"
    if not path.is_file():
        return FALLBACK
    text = path.read_text(encoding="utf-8")
    line = " ".join(text.split())
    return line or FALLBACK


def validate(entry: str) -> None:
    """Enforce the gate, with an actionable error on failure."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise SystemExit(
            f"error: entry is {len(entry)} characters; "
            f"the gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    if not entry.strip():
        raise SystemExit("error: entry is only whitespace")
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise SystemExit("error: entry must be one line, unpadded")
    if not entry.endswith("."):
        raise SystemExit("error: entry must end with a period")


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    if args:
        raise SystemExit(f"error: unknown argument(s): {' '.join(args)}")

    entry = load_entry()
    validate(entry)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    written = out_path.read_text(encoding="utf-8")
    if written != entry + "\n":
        raise SystemExit(f"error: read-back mismatch at {out_path}")
    print(entry)


if __name__ == "__main__":
    main()
