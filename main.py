"""Entry for Phone at 1%: The Funniest Excuse.

The phone pleads its service record before it dies: 214 photos, 6 maps,
and one 3 a.m. text from an ex. After all that, 1% is not a failure,
it is a boundary — and the owner can go and find a charger.

Standard library only and fully deterministic. The program checks the
140-character gate, then writes one line to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the sandbox sets that variable.
"""

from __future__ import annotations

import os
from pathlib import Path

LIMIT = 140
LINE = (
    "I survived 214 photos, 6 maps and your ex's 3 a.m. text — 1% is "
    "where I draw the line. Go find a charger."
)


def main() -> int:
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line is {len(LINE)} characters, limit is {LIMIT}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
