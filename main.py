#!/usr/bin/env python3
"""Offline entry writer: one sentence from a houseplant that died on vacation."""

import os
import stat
from pathlib import Path

LINE = (
    "Nine days, one overwatering neighbor, and a window that gets four "
    "minutes of sun — I didn't die, I resigned with dignity."
)
MAX_CHARS = 200


def check_gate() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap {MAX_CHARS}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be exactly one sentence"
    assert "http" not in LINE and "@" not in LINE, "no links or account names"


def main() -> None:
    check_gate()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {entry} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
