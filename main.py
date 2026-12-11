#!/usr/bin/env python3
"""Write one funny excuse for being late."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late - my GPS said 'recalculating' with such confidence "
    "that I followed it, in case it knew a better life for me than this meeting.\n"
)

# Gate: one line, 1-200 characters.
assert 1 <= len(EXCUSE) <= 200 and EXCUSE.count("\n") == 1


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
