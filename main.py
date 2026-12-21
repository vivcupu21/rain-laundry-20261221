#!/usr/bin/env python3
"""Write the entry image: rain starting the second the laundry goes out.

The picture itself was drawn ahead of time and ships beside this file as
laundry.png (1024x1024, palette PNG). The grader sandbox has no imaging
libraries and a read-only filesystem, so this program only has to move
those exact bytes into the output directory the harness points at.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "laundry.png"


def output_dir() -> Path:
    """Where the harness wants entry.png; /output when it does not say."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def main() -> int:
    if not ARTWORK.is_file():
        print(f"missing artwork: {ARTWORK}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    # Byte-for-byte copy: the gate measures this exact file, so no
    # re-encoding, no metadata rewriting, nothing clever.
    with ARTWORK.open("rb") as src, dest.open("wb") as out:
        shutil.copyfileobj(src, out, length=64 * 1024)
    size = dest.stat().st_size
    if size != ARTWORK.stat().st_size:
        print(f"short copy: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
