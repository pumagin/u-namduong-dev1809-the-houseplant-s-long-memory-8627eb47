"""The Houseplant's Long Memory — entry program.

Writes one line, the note a houseplant leaves for the person who
forgot to water it, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Output directory resolution (harness program/v1):
- MAKEFUN_OUTPUT_DIR unset: ./out (relative to the repo root)
- absolute: use as-is
- relative: resolve from the repo root
The output directory is created if needed, never deleted.
"""

import os
from pathlib import Path

LINE = (
    "No hurry at all — I've been counting the days by the rings my pot "
    "leaves on the sill, and my leaves have learned to droop so politely "
    "you might not even notice."
)


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        out_dir = Path(raw)
        if not out_dir.is_absolute():
            out_dir = repo_root / out_dir
    else:
        out_dir = repo_root / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
