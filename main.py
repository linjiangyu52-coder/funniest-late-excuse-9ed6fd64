#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line to /output/entry.txt. The excuse is delivered
deadpan: a funeral, an alibi, and a cat who remains the prime suspect.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I was at a housefly's funeral confirming my cat's "
    "alibi; he's still the prime suspect."
)


def check(line: str) -> str:
    """The gate takes UTF-8 text of 1 to 200 characters on one line."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"excuse is {len(line)} characters, gate allows 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("excuse must be a single non-empty line")
    return line


def main() -> None:
    line = check(EXCUSE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()