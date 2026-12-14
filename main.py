#!/usr/bin/env python3
"""Write a tiny invented holiday for today to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Last Sun Patch Day: at 4:47, drag one chair into the last light, "
    "peel a clementine, and save the final segment for whoever's late."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
