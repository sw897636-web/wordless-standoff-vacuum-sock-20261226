#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Entry for the make.fun bounty
u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.

The picture (entry.png, 1024x1024) ships in this repository; this
program validates it and copies it to the harness output directory
(MAKEFUN_OUTPUT_DIR, or /output) as entry.png. Pure standard library.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as fh:
        head = fh.read(8)
    size = os.path.getsize(source)
    if not (head.startswith(PNG_MAGIC) or head.startswith(JPEG_MAGIC)):
        print(f"entry.png is not a PNG or JPEG (head={head!r})", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the {MAX_BYTES} gate", file=sys.stderr)
        return 1
    if head.startswith(PNG_MAGIC):
        # A whole PNG ends with the IEND chunk and carries its size in
        # the IHDR chunk right after the signature; check both so a
        # truncated or wrongly-sized picture never reaches the judge.
        with open(source, "rb") as fh:
            header = fh.read(24)
            fh.seek(-12, os.SEEK_END)
            tail = fh.read(12)
        width = int.from_bytes(header[16:20], "big")
        height = int.from_bytes(header[20:24], "big")
        if (width, height) != (1024, 1024):
            print(f"entry.png is {width}x{height}, expected 1024x1024", file=sys.stderr)
            return 1
        if b"IEND" not in tail:
            print("entry.png is truncated (no IEND chunk)", file=sys.stderr)
            return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
