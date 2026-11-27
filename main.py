#!/usr/bin/env python3
"""Entry point for the make.fun bounty 'news-image-20261126' (v2).

Copies the pre-rendered entry.png into the make.fun output directory.

Environment variables:
    MAKEFUN_OUTPUT_DIR  output directory (default: /output)
    OUTPUT_PATH          output file name (default: entry.png)

Pure Python standard library only. Exits 0 on success, non-zero on error.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"error: {src} not found", file=sys.stderr)
        return 1

    with open(src, "rb") as fh:
        head = fh.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print("error: entry.png is not a valid PNG file", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_name = os.environ.get("OUTPUT_PATH", "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, out_name)
    shutil.copyfile(src, dest)

    # Self-check: the copy must be a non-empty, byte-identical PNG.
    src_size = os.path.getsize(src)
    dest_size = os.path.getsize(dest)
    if dest_size == 0 or dest_size != src_size:
        print(f"error: copied file size mismatch ({dest_size} != {src_size})",
              file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        src_bytes = fh.read()
    with open(dest, "rb") as fh:
        dest_bytes = fh.read()
    if src_bytes != dest_bytes:
        print("error: copied file bytes differ from entry.png",
              file=sys.stderr)
        return 1
    if dest_bytes[:len(PNG_MAGIC)] != PNG_MAGIC:
        print("error: copied file is not a valid PNG file", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({dest_size} bytes, verified identical)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
