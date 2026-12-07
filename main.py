"""Restore today's front-page image from its embedded base64 payload.

The picture itself travels inside this repository as plain text
(entry_png_b64.txt), so the program needs nothing beyond the standard
library: read the text, decode it, drop the bytes where the grader
expects them.
Kept deliberately boring: no image library, no network, no surprises.
"""

import base64
import os
import stat
import sys

PAYLOAD_NAME = "entry_png_b64.txt"
OUTPUT_NAME = "entry.png"


def bot_dir():
    # The runner mounts the repository read-only and names it via env.
    return os.environ.get("MAKEFUN_BOT_DIR", "/bot")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def load_image_bytes():
    path = os.path.join(bot_dir(), PAYLOAD_NAME)
    with open(path, "r", encoding="ascii") as handle:
        encoded = "".join(handle.read().split())
    return base64.b64decode(encoded)


def main():
    data = load_image_bytes()
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, OUTPUT_NAME)
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
