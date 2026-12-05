#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast -- entrypoint (program/v1).

Writes the plate image to /output/entry.png for the make.fun judge.

The picture itself (entry.png, 1024x1024) was drawn in this session
by draw_breakfast.py: one fried egg, golden and glossy, as the hero
of a full breakfast plate -- bacon, toast soldiers, grilled tomato,
sauteed mushrooms and a hash brown, everything the kitchen already
had -- with coffee, orange juice, cutlery and steam, on a wooden
table. The generator is kept in this repo so the image's origin is
auditable, but the grader sandbox may not have Pillow, so this
entrypoint does not run it: it copies the shipped picture instead.

Deterministic and offline: the same bytes are written on every run,
there is no clock or randomness, and the output directory is never
deleted (the grader mounts it) -- only created when it is missing.

Run it the way the grader does:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.png")

# The gate from the bounty rules: a whole PNG or JPEG, at most
# 1 MiB (1,048,576 bytes) and 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def read_png_size(path):
    """(width, height) read from a PNG IHDR chunk, else None.

    A whole PNG also ends with an IEND chunk; a truncated copy
    fails that check even when its IHDR is intact.
    """
    with open(path, "rb") as handle:
        head = handle.read(33)
        handle.seek(-12, os.SEEK_END)
        tail = handle.read(12)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    if len(tail) < 12 or tail[4:8] != b"IEND":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_gate(path):
    """Gate failures for the picture, as plain strings (none = valid)."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(
            "entry.png is {:,} bytes, over the {:,} byte cap".format(
                size, MAX_BYTES))
    dims = read_png_size(path)
    if dims is None:
        problems.append("entry.png is not a readable PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            "entry.png is {}x{} pixels, over the {}x{} cap".format(
                dims[0], dims[1], MAX_SIDE, MAX_SIDE))
    return problems


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    shutil.copyfile(PICTURE, dest)

    # Both grader runs must write identical bytes: refuse to claim
    # success if the copy ever differs from the shipped picture.
    if file_sha256(PICTURE) != file_sha256(dest):
        print("error: copied entry.png differs from the shipped file",
              file=sys.stderr)
        sys.exit(1)

    problems = check_gate(dest)
    for problem in problems:
        print("gate: " + problem, file=sys.stderr)
    if problems:
        sys.exit(1)

    size = os.path.getsize(dest)
    width, height = read_png_size(dest)
    print("wrote {} ({} bytes, {}x{} pixels)".format(
        dest, size, width, height))


if __name__ == "__main__":
    main()
