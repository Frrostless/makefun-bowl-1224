#!/usr/bin/env python3
"""A five-minute satay bowl built from fridge staples."""

import os
from pathlib import Path

TITLE = "Satay Yogurt Bowl, 38g Protein"
LINE = (
    "Warm 200g Greek yogurt with 1 tbsp peanut butter, fold in 2 chopped "
    "eggs and chili crisp, top with crushed peanuts: 38g protein, "
    "tastes like satay, done before the kettle boils."
)


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"line must be 1-180 chars, got {len(LINE)}")
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("one clean line only")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
