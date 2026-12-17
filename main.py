#!/usr/bin/env python3
"""Three steps that save the pale rice and leave the scorch behind.

Revision: each step keeps one verb so it reads as a rescue, not a lecture.
"""

import os
from pathlib import Path

ENTRY = (
    "1. Kill the heat; keep the lid shut 2 minutes so steam loosens "
    "the top, not the smoke. "
    "2. Spoon pale rice sideways into a warm bowl, stopping 1 cm "
    "above the scorch; never scrape. "
    "3. Lay bread on top, cover with a damp towel 5 minutes to absorb "
    "smoke, discard bread, fluff."
)
CAP = 280


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= CAP, len(text)
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
