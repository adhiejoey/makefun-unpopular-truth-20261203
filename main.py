#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry gate.

Reads the single-sentence entry stored next to this file, checks it
against the bounty rules (valid UTF-8, 1-200 characters, exactly one
sentence on exactly one line), and drops a byte-for-byte copy into
the output directory the harness provides.

Run it with:  python3 main.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_CHARS = 200
MIN_CHARS = 1
END_MARKS = ".!?"
SOURCE_NAME = "entry.txt"


class EntryFault(Exception):
    """Raised when the entry breaks one of the bounty rules."""


def script_home() -> Path:
    return Path(__file__).resolve().parent


def pull_entry() -> bytes:
    target = script_home() / SOURCE_NAME
    try:
        return target.read_bytes()
    except FileNotFoundError:
        raise EntryFault(f"missing {SOURCE_NAME} next to main.py") from None
    except OSError as exc:
        raise EntryFault(f"could not read {SOURCE_NAME}: {exc}") from None


def decode_entry(raw: bytes) -> str:
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise EntryFault(f"entry is not valid UTF-8: {exc}") from None


def inspect_sentence(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise EntryFault(
            f"entry is {len(text)} characters long; "
            f"the bounty wants {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise EntryFault("entry must be a single line with no line breaks")
    marks = [ch for ch in text if ch in END_MARKS]
    if len(marks) != 1:
        raise EntryFault(
            f"entry has {len(marks)} sentence-ending marks "
            f"({''.join(marks) or 'none'}); it needs exactly one, "
            "and it must close the entry"
        )
    if text[-1] not in END_MARKS:
        raise EntryFault("the single sentence-ending mark must close the entry")


def deliver(raw: bytes) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / SOURCE_NAME
    dest.write_bytes(raw)
    return dest


def run() -> int:
    try:
        raw = pull_entry()
        text = decode_entry(raw)
        inspect_sentence(text)
        dest = deliver(raw)
    except EntryFault as exc:
        print(f"entry rejected: {exc}", file=sys.stderr)
        return 1
    print(f"entry accepted ({len(text)} chars) -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
