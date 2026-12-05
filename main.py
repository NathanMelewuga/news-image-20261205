#!/usr/bin/env python3
"""Hand over the 5 December 2026 news picture to the grader.

The picture itself (entry.png: a newspaper front page summing up
Saturday 5 December 2026 world news) was drawn when the entry was built
and lives in this repository. All this program does is place a copy of
it at $MAKEFUN_OUTPUT_DIR/entry.png, byte for byte, and refuse to
report success if the copy is not identical to the original.

Pure standard library, no network, no clock, no randomness: running
it twice writes the same bytes twice.

Usage:  MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
MAX_BYTES = 1024 * 1024


def source_path() -> Path:
    """Locate entry.png in the repository directory."""
    base = Path(__file__).resolve().parent
    override = os.environ.get("MAKEFUN_BOT_DIR")
    if override:
        base = Path(override)
    return base / IMAGE_NAME


def destination() -> Path:
    """The output path the grader reads."""
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    return out / IMAGE_NAME


def main() -> int:
    src = source_path()
    dst = destination()
    try:
        data = src.read_bytes()
    except OSError as exc:
        print(f"Could not read {IMAGE_NAME}: {exc}", file=sys.stderr)
        return 1
    try:
        dst.write_bytes(data)
    except OSError as exc:
        print(f"Could not deliver {IMAGE_NAME}: {exc}", file=sys.stderr)
        return 1
    if dst.read_bytes() != data:
        print(f"{IMAGE_NAME}: delivered bytes differ from the source",
              file=sys.stderr)
        return 1
    # The judge only accepts a real image under the size cap, so check
    # the PNG magic bytes and the 1 MiB limit before claiming success:
    # a corrupt or oversized file should fail here, not be scored invalid.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print(f"{IMAGE_NAME} is not a valid PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"{IMAGE_NAME} is {len(data)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    print(f"Delivered {IMAGE_NAME}: {len(data)} bytes, verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
