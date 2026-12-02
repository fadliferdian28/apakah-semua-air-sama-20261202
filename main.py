# SPDX-License-Identifier: MIT
"""Apakah semua air sama? — writes the one-line answer to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = "Tidak — kalau semua air sama, kenapa air keran gratis dan air mineral bisa lebih mahal dari bensin?"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    assert back == ENTRY, "entry.txt does not match the entry"


if __name__ == "__main__":
    main()
