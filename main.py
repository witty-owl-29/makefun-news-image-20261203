#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203.

Copies the bundled entry.png next to this file into the output
directory as entry.png. The output directory is provided by the
grader (MAKEFUN_OUTPUT_DIR or /output); it is never removed.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC) or b"IEND" not in data[-16:]:
        sys.stderr.write("entry.png is not a complete PNG file\n")
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    tmp = dst + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
