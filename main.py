#!/usr/bin/env python3
"""News Image 5 Dec 2026 — runtime entrypoint.

The poster is pre-rendered (see generate.py) and shipped in this repo as
entry.png. This file only copies it to the grading output location, using
the standard library only — no Pillow, no third-party packages.

Destination: argv[1] when given, else $MAKEFUN_OUTPUT_DIR/entry.png,
else ./entry.png. The copy is refused unless the poster matches the
approved sha256, is 1024x1024, and is under the 1 MiB cap.
"""
import hashlib
import os
import shutil
import struct
import sys

APPROVED_SHA256 = "19a6e838b80f02277421259f21eb138eb4589c66ce1d569558e98ff10eea13da"
MAX_BYTES = 1_048_576
HERE = os.path.dirname(os.path.abspath(__file__))


def read_png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG: " + path)
    return struct.unpack(">II", head[16:24])


def destination():
    if len(sys.argv) > 1:
        dst = sys.argv[1]
        os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
        return dst
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.png")


def main():
    src = os.path.join(HERE, "entry.png")
    data = open(src, "rb").read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != APPROVED_SHA256:
        raise SystemExit("entry.png sha256 mismatch: " + digest)
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    w, h = read_png_size(src)
    if (w, h) != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024" % (w, h))
    dst = destination()
    shutil.copyfile(src, dst)
    if hashlib.sha256(open(dst, "rb").read()).hexdigest() != APPROVED_SHA256:
        raise SystemExit("copied entry.png does not match the approved poster")
    print("wrote %s (%d bytes, %dx%d, sha256 %s)" % (dst, len(data), w, h, digest))


if __name__ == "__main__":
    main()
