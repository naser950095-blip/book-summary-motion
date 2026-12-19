#!/usr/bin/env python3
"""Measure whether an effect (glow, depth of field, blur, scrim, compression) has softened on-screen text:
the text clarity check of rules/DESIGN-SYSTEM.md §4 and skills/core/pillow-frame-qa/SKILL.md §4.1.
A generic check tool like motion_check.py, not scene code: the frames and every output stay outside the
repository. Needs Pillow and numpy.

  python3 tools/text_clarity_check.py --ref ref.png --frame final.png --box 600,420,1320,560 \
      --out /outside/the/repo/<scene>/clarity/<beat> [--min-sharpness 0.75] [--max-halo 0.22] [--max-growth 2]

  --ref    the same moment with the text effects off: the EffectCraft frame rendered with Glow and depth of
           field switched off on the text layers, or the Remotion plane at its rest position over the same
           background. Same size and position as --frame.
  --frame  the real frame with every effect on (EffectCraft render_frame, or a frame from the compressed draft).
  --box    the text's box in frame pixels, x0,y0,x1,y1 (from the layer manifest).

Measures, inside the box:
  sharpness  mean gradient on the letter edges in --frame divided by the same in --ref. Glow and blur lower it.
  halo       how far the gaps between letters and inside them (counters) moved toward the ink colour, as a share
             of the ink-to-background contrast in --ref. Above about a fifth, letters start to merge into blobs.
  growth     how many pixels the ink box grew on its widest side. A glow that spreads the letters grows it.
Writes report.json and compare.png (ref | frame | difference, scaled up) for the eye. Exit code 1 when a limit
fails. The limits are inferred from synthetic tests (2026-12-18) and calibrated on the first scene.
"""
import argparse
import json
import sys
from pathlib import Path


def luminance(a):
    return a[..., 0] * 0.2126 + a[..., 1] * 0.7152 + a[..., 2] * 0.0722


def gradient(l):
    import numpy as np
    gx = np.zeros_like(l)
    gy = np.zeros_like(l)
    gx[:, 1:-1] = (l[:, 2:] - l[:, :-2]) / 2
    gy[1:-1, :] = (l[2:, :] - l[:-2, :]) / 2
    return np.hypot(gx, gy)


def dilate(mask, r):
    import numpy as np
    out = mask.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy > r * r:
                continue
            out |= np.roll(np.roll(mask, dy, 0), dx, 1)
    return out


def ink_box(mask):
    import numpy as np
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ref", required=True)
    p.add_argument("--frame", required=True)
    p.add_argument("--box", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--min-sharpness", type=float, default=0.75)
    p.add_argument("--max-halo", type=float, default=0.22)
    p.add_argument("--max-growth", type=int, default=2)
    p.add_argument("--ink-threshold", type=float, default=0.5,
                   help="share of the ink-to-background contrast that counts as ink (default 0.5)")
    a = p.parse_args()

    import numpy as np
    from PIL import Image

    repo = Path(__file__).resolve().parent.parent
    for path in (a.ref, a.frame, a.out):
        if Path(path).resolve().is_relative_to(repo):
            sys.exit("the frames and --out stay outside the repository (rules/PIPELINE.md §5)")

    ref_im = Image.open(a.ref).convert("RGB")
    frame_im = Image.open(a.frame).convert("RGB")
    if ref_im.size != frame_im.size:
        sys.exit(f"--ref is {ref_im.size} and --frame is {frame_im.size}: render both at the same size")
    x0, y0, x1, y1 = (int(v) for v in a.box.split(","))
    ref = np.asarray(ref_im.crop((x0, y0, x1, y1)), dtype=np.float64) / 255
    frame = np.asarray(frame_im.crop((x0, y0, x1, y1)), dtype=np.float64) / 255
    lr, lf = luminance(ref), luminance(frame)

    # background = the box border in the reference; ink = pixels far from it
    border = np.concatenate([lr[0], lr[-1], lr[:, 0], lr[:, -1]])
    bg = float(np.median(border))
    contrast_full = np.abs(lr - bg)
    span = float(np.percentile(contrast_full, 99))
    if span < 0.05:
        sys.exit("no text found in the box of --ref: check --box")
    ink = contrast_full >= a.ink_threshold * span
    ink_level = float(np.median(lr[ink]))
    sign = 1.0 if ink_level > bg else -1.0

    # letter edges: ink pixels next to non-ink, and non-ink pixels next to ink
    edges = dilate(ink, 1) & dilate(~ink, 1)
    g_ref, g_frame = gradient(lr), gradient(lf)
    sharp_ref = float(g_ref[edges].mean())
    sharpness = float(g_frame[edges].mean() / sharp_ref) if sharp_ref > 0 else 0.0

    # halo: non-ink pixels within 4 px of ink (gaps and counters), shift toward the ink colour
    near = dilate(ink, 4) & ~dilate(ink, 1)
    shift = sign * (lf[near] - lr[near])
    halo = float(max(shift.mean(), 0.0) / abs(ink_level - bg)) if near.any() else 0.0

    # growth of the ink box, measured with the same threshold on the frame
    ink_f = np.abs(lf - bg) >= a.ink_threshold * span
    b_ref, b_frame = ink_box(ink), ink_box(ink_f)
    growth = 0
    if b_ref and b_frame:
        growth = max(b_ref[0] - b_frame[0], b_ref[1] - b_frame[1], b_frame[2] - b_ref[2], b_frame[3] - b_ref[3], 0)

    fails = []
    if sharpness < a.min_sharpness:
        fails.append(f"sharpness {sharpness:.2f} < {a.min_sharpness}")
    if halo > a.max_halo:
        fails.append(f"halo {halo:.2f} > {a.max_halo}")
    if growth > a.max_growth:
        fails.append(f"growth {growth} px > {a.max_growth}")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    report = {"ref": a.ref, "frame": a.frame, "box": [x0, y0, x1, y1],
              "sharpness": round(sharpness, 3), "halo": round(halo, 3), "growth_px": int(growth),
              "limits": {"min_sharpness": a.min_sharpness, "max_halo": a.max_halo, "max_growth": a.max_growth},
              "pass": not fails, "fails": fails}
    (out / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))

    diff = np.clip(np.abs(frame - ref) * 4, 0, 1)
    strip = np.concatenate([ref, frame, diff], axis=1)
    im = Image.fromarray((strip * 255).round().astype("uint8"))
    scale = max(1, 1200 // im.width)
    im.resize((im.width * scale, im.height * scale), Image.NEAREST).save(out / "compare.png")

    print(json.dumps(report, ensure_ascii=False))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
