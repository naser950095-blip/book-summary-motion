#!/usr/bin/env python3
"""Before/after image for the viewer review (rules/ROUNDS.md §1.1): the first round beside the last, same height.

    python3 before_after.py --before review/round-1/frame.png --after review/round-3/frame.png \
        --out review/before-after.png [--labels "round 1" "round 3"]

Labels are Latin on purpose (no Arabic shaping needed here). Needs Pillow. Writes one PNG and prints its path.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--before", required=True, type=Path)
    ap.add_argument("--after", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--labels", nargs=2, default=["before", "after"])
    ap.add_argument("--height", type=int, default=720, help="height of each side (default 720)")
    a = ap.parse_args()

    sides = []
    for path in (a.before, a.after):
        im = Image.open(path).convert("RGBA")
        bg = Image.new("RGBA", im.size, (128, 128, 128, 255))  # grey shows transparency without hiding edges
        im = Image.alpha_composite(bg, im).convert("RGB")
        w = round(im.width * a.height / im.height)
        sides.append(im.resize((w, a.height), Image.LANCZOS))

    gap, bar = 24, 56
    canvas = Image.new("RGB", (sides[0].width + gap + sides[1].width, a.height + bar), (24, 24, 24))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.load_default(size=32)
    except TypeError:  # Pillow older than 10.1
        font = ImageFont.load_default()
    x = 0
    for side, label in zip(sides, a.labels):
        canvas.paste(side, (x, bar))
        draw.text((x + 16, 12), label, fill=(240, 240, 240), font=font)
        x += side.width + gap
    a.out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(a.out)
    print(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
