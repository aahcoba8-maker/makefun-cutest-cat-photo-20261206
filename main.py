#!/usr/bin/env python3
"""Butterfly on Her Nose — make.fun entry for the Cutest Cat Photo Contest.

Writes one picture of a kitten to the output directory as entry.png.

The picture (picture.jpg, shipped next to this script) shows a grey-and-white
kitten gazing up in wonder, an orange butterfly resting on her pink nose,
one paw raised with pink toe beans, in warm morning light against a clean
cream background. It was prepared for this entry by re-encoding the
session's source image to 1024x1024 JPEG.

Stdlib only, no network, fully deterministic: this program simply copies
the prepared picture to the output location, verifying the copy is complete.
"""
import os
import shutil
import sys

PICTURE = "picture.jpg"
OUTPUT_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, PICTURE)
    if not os.path.isfile(src):
        print("error: %s not found next to main.py" % PICTURE, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(src, dst)
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if dst_size != src_size:
        print("error: copied size %d differs from source size %d"
              % (dst_size, src_size), file=sys.stderr)
        return 1
    # Sanity-check the copy is a whole JPEG: SOI marker at the start and
    # EOI marker at the end, so a truncated copy can never pass silently.
    with open(dst, "rb") as fh:
        head = fh.read(2)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8" or tail != b"\xff\xd9":
        print("error: %s is not a whole JPEG" % dst, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, dst_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
