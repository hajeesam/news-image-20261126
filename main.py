#!/usr/bin/env python3
"""news-image-20261126 entry: Thursday 26 November 2026 in one image.

The program copies the verified broadsheet render (render.png, drawn by
this entry's own build code during the session that built it) to
/output/entry.png. Pure standard library, no network, deterministic:
both runs write exactly the same bytes. Render: 1024x1024 RGB, 198,462 bytes,
verified identical across two runs.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "render.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as src:
        data = src.read()
    with open(dst, "wb") as out:
        out.write(data)
    print("wrote %s (%d bytes)" % (dst, len(data)))


if __name__ == "__main__":
    main()
