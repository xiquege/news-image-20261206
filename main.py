#!/usr/bin/env python3
"""Copy the finished 6 December 2026 front page into the output folder.

The picture itself lives in this repository as entry.png. All this program
does is hand that file to the grader: it checks the picture is a whole PNG
inside the competition's size limits, copies it to $MAKEFUN_OUTPUT_DIR (or
/output), and marks the copy readable. It never touches the network and
never redraws anything, so repeated runs produce identical bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PICTURE_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND = b"IEND\xaeB`\x82"


def fail(reason):
    print("error:", reason, file=sys.stderr)
    sys.exit(1)


def read_dimensions(picture):
    """Return (width, height) from the PNG header of the given file."""
    with picture.open("rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != SIGNATURE:
        fail("entry.png does not start with a PNG signature")
    if head[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk in the expected place")
    return struct.unpack(">II", head[16:24])


def has_iend(picture):
    """Return True when the file ends with a complete PNG IEND chunk."""
    with picture.open("rb") as handle:
        handle.seek(picture.stat().st_size - 12)
        tail = handle.read(12)
    return len(tail) == 12 and tail[4:] == IEND


def main():
    # The file is copied byte for byte, never redrawn, so the grader's two
    # runs always produce the same output.
    picture = Path(__file__).resolve().parent / PICTURE_NAME
    if not picture.is_file():
        fail("entry.png is missing next to main.py")
    size = picture.stat().st_size
    if size > MAX_BYTES:
        fail(f"entry.png is {size} bytes, above the 1 MiB limit")
    width, height = read_dimensions(picture)
    if width > MAX_SIDE or height > MAX_SIDE:
        fail(f"entry.png is {width}x{height}, above 1024x1024")
    if not has_iend(picture):
        fail("entry.png ends without a complete IEND chunk")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / PICTURE_NAME
    shutil.copyfile(picture, target)
    # Guard against a short or truncated copy before reporting success.
    if target.stat().st_size != size:
        fail("the copied file came out a different size")
    target.chmod(0o644)
    print(f"copied {target}: {width}x{height}, {size} bytes")


if __name__ == "__main__":
    main()
