"""Entry for make.fun bounty: What Your Smart Fridge Judges You For at 2 AM.

Writes the fridge's group-chat sentence to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "Fourth 2 AM opening: "
    "the yogurt has been stared at so long "
    "it thinks it's in a relationship."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
