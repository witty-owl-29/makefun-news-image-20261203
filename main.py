#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203.

Copies the bundled entry.png (the 3 December 2026 front page) into the
output directory named by $MAKEFUN_OUTPUT_DIR, defaulting to /output.
Deterministic: a plain byte copy with no timestamps and no randomness,
so two runs produce byte-identical output. The output directory is
created if missing and is never deleted.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
