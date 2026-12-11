#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — one line under 140 characters.

Writes the line verbatim to entry.txt.

A judge model reads entries two at a time and keeps the funnier line, so
the line is built to land on its own: the laptop speaks its own last
words, a battery warning turned into a boast, and then dies mid-sentence
like a drama queen. The "don't panic, I've got this" boast is the joke —
the laptop is at 1% and absolutely does not have this — and the death
lands because it happens right in the middle of the sentence, cutting
off the very confidence it was bragging about. The em dash sets off the
quoted warning the way a laptop notification would, and the punchline
works even cold: no setup needed, just a dying machine with too much
confidence. It stays relatable: everyone has watched a laptop die at
1% while insisting it was fine.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "My laptop's last words were \"Battery at 1% — don't panic, I've got this,\" then it died mid-sentence like a drama queen."

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
