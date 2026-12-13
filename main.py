#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Writes the single-line price call to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). The call, made Sun 13 Dec 2026
with BTC near $47,700 after an 11% weekly bounce off the 10 Dec flush:
positioning is washed out ($10B of Q4 long liquidations, fear at 7), so
thin pre-Christmas books favour a short-covering grind back toward the
$50k breakdown level rather than a fresh leg down.
"""

import os
from pathlib import Path

LINE = (
    "BTC closes Fri Dec 18 at $49,850: $10B of Q4 long liquidations washed "
    "out leverage, so thin pre-Christmas books let short-covering grind "
    "it back to $50k."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate allows 160"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)}-char call to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
