#!/usr/bin/env python3
"""Write this entry's group chat name to the competition output directory.

The artifact lives in entry.txt beside this file, so the text that is judged
is the text in the repository. Output is byte-identical on every run.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
MAX_CHARS = 140


def load_name() -> str:
    """Return the chat name: one line, no surrounding whitespace."""
    return SOURCE.read_text(encoding="utf-8").strip()


def check(name: str) -> None:
    """Fail loudly rather than ship something the gate would reject."""
    if not name:
        sys.exit("entry.txt is empty or only whitespace")
    if len(name) > MAX_CHARS:
        sys.exit(f"entry is {len(name)} characters, limit is {MAX_CHARS}")
    if "\n" in name:
        sys.exit("entry must be a single line")


def main() -> None:
    name = load_name()
    check(name)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(name, encoding="utf-8")

    print(f"wrote {len(name)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
