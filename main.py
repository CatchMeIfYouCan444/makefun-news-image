#!/usr/bin/env python3
"""
Sum up the world's news in one image - make.fun bounty entry program.

The front-page image itself is drawn ahead of time with Pillow (a full
newspaper-style layout: masthead, headline columns, a bar chart of the
day's numbers) and stored in this repository as base64 text in
entry_png_b64.txt - the decoded bytes are a 1024x1024 palette PNG of
about 35 KB, far under the bounty's 1 MiB cap.

This program is deliberately standard-library only, so it runs in the
grader's bare python3 sandbox (no Pillow, no font files, read-only
repository, working directory /): it decodes the stored image and
writes it, byte for byte, to entry.png inside the output directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output, then to the
current directory for local runs). Deterministic: same bytes every run.
"""

import base64
import os

DATA_NAME = "entry_png_b64.txt"
OUT_NAME = "entry.png"


def image_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, DATA_NAME), "r", encoding="ascii") as fh:
        return base64.b64decode("".join(fh.read().split()))


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.getcwd()
    return os.path.join(out_dir, OUT_NAME)


def main():
    # Write to a fresh file in the output dir and leave it world-readable,
    # as the grader reads it back as a different user.
    target = output_path()
    with open(target, "wb") as fh:
        fh.write(image_bytes())
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
