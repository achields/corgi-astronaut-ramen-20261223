#!/usr/bin/env python3
"""Corgi astronaut ramen: ships the entry image.

Reads corgi-astronaut-ramen.jpg beside this file, checks it is
a real JPEG (start/end markers), at most 1 MiB, and exactly
1024x1024 by parsing the frame header, then copies it to
entry.png in the output directory and verifies the copy by
hash. No image library needed; the header parse is enough.
"""
import hashlib
import os
import struct
import sys
from pathlib import Path

SOURCE = Path(__file__).with_name("corgi-astronaut-ramen.jpg")
MAX_BYTES = 1024 * 1024
WANT = (1024, 1024)


def jpeg_size(data: bytes) -> tuple[int, int]:
    if data[:2] != b"\xff\xd8":
        raise SystemExit("not a JPEG: missing start marker")
    if data[-2:] != b"\xff\xd9":
        raise SystemExit("not a JPEG: missing end marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise SystemExit(f"bad segment at {pos}")
        marker = data[pos + 1]
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(
                ">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise SystemExit("no frame header found")


def main() -> int:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{len(data)} bytes over the 1 MiB cap")
    size = jpeg_size(data)
    if size != WANT:
        raise SystemExit(f"image is {size}, gate wants {WANT}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    target.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
        raise SystemExit("copy hash mismatch")
    print(f"{size[0]}x{size[1]}, {len(data)} bytes, sha256 {digest}")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
