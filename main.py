#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe entry: short DIY recipe, <=1000 chars.

Reads entry.txt beside this script, validates it against the bounty gate
(public notes, proportions, dilution, maceration), writes /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
LIMIT = 1000
NOTES = ("saffron", "jasmine", "ambroxan", "cedar", "fir", "oakmoss")


def load() -> str:
    raw = SRC.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("entry.txt must not start with a UTF-8 BOM")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("entry.txt must not end with a newline")
    return raw.decode("utf-8")


def validate(text: str) -> list[str]:
    bad = []
    if "\n" in text or "\r" in text:
        bad.append("must be a single block of text")
    if text != text.strip() or "  " in text:
        bad.append("no leading, trailing or double spaces")
    if not 1 <= len(text) <= LIMIT:
        bad.append(f"must be 1-{LIMIT} chars, got {len(text)}")
    low = text.lower()
    for note in NOTES:
        if note not in low:
            bad.append(f"recipe must cover the {note} note")
    for step in ("ml", "macerate", "patch-test"):
        if step not in low:
            bad.append(f"recipe must include {step}")
    return bad


def report(text: str) -> None:
    print(f"recipe ok: {len(text)}/{LIMIT} chars, {len(NOTES)} public notes covered")


def main() -> int:
    text = load()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    report(text)
    print(f"wrote {len(text)} chars to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
