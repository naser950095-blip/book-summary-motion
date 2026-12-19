#!/usr/bin/env python3
"""Check an AniCraft PNG sequence before it goes to EffectCraft: the review round of
skills/core/anicraft-part-animation/SKILL.md §8 (R2-R7). A generic check tool like vector_rig_check.py,
not scene code: the sequence, the tracks file and every output stay outside the repository. Needs Pillow.

  python3 tools/motion_check.py <scene>/planes/<id>-<motion>/ --out /outside/the/repo/<id>/motion \
      [--loop] [--hold 40-55] [--max-freeze 8] [--keys 0,4,7,11] \
      [--tracks tracks.json] [--travel 8] [--slip 1] [--alpha 250] [--walk]

  --loop        the motion loops: check the seam (R6)
  --hold a-b    frames a..b (0-based, inclusive) are a hold written in the identity card; repeatable (R4)
  --max-freeze  most identical frames in a row allowed outside a hold (default 8, R4)
  --keys        frames for the key pose sheet keys.png (R2); every frame goes into onion.png anyway
  --tracks      JSON with joint and foot positions per frame, in stage px, written by the agent from
                bone.info (armature) or layer.parents space x pivot_px (parenting):
                  {"points": {"knee-left": [[x, y], ...one per frame, or null], "foot-left": [...], "hip": [...]},
                   "joints": ["knee-left", ...],               # R5: alpha at each must stay >= --alpha
                   "contacts": {"foot-left": [[0, 9]], ...},   # R3: stance frames, as in the motion record
                   "hip": "hip"}                               # R7: the point whose height is counted
  --travel      px per frame the plane moves in EffectCraft for a walk in place, signed (+ = right). The stance
                foot's screen position is its sequence position + travel x frame (R3, skill P9)
  --slip        most a stance foot may move on screen, px at stage size (default 1, R3)
  --alpha       least alpha at a joint (default 250, R5)
  --walk        a walk cycle: the hip track must show two lows and two highs (R7)

Writes report.txt, onion.png (every frame at 30% over the cream surface) and keys.png. Exit code 1 when a
check fails. The numbers are inferred (skill §8) and calibrated in the first scene.
"""
import argparse
import json
import sys
from pathlib import Path

CREAM = (0xF2, 0xDE, 0xC8)   # daylight_cream, rules/DESIGN-SYSTEM.md §1


def load(seq):
    from PIL import Image
    files = sorted(p for p in Path(seq).iterdir() if p.suffix.lower() == ".png")
    if not files:
        sys.exit(f"no PNG files in {seq}")
    frames = [Image.open(p) for p in files]
    return files, frames


def mean_diff(a, b):
    from PIL import ImageChops, ImageStat
    return sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 4


def spans(args):
    out = []
    for h in args.hold or []:
        a, _, b = h.partition("-")
        out.append((int(a), int(b or a)))
    return out


def check_freeze(frames, args, ok, bad, report_note):
    from PIL import ImageChops
    holds, run, start, worst = spans(args), 1, 0, (1, 0)

    def close(s, n):
        nonlocal worst
        if n > args.max_freeze and not any(a <= s and s + n - 1 <= b for a, b in holds):
            bad(f"R4 freeze: frames {s}-{s + n - 1} are {n} identical frames in a row (most {args.max_freeze}). "
                "Add a moving-hold layer, or declare the hold with --hold and in the identity card")
        worst = max(worst, (n, s))

    for i in range(1, len(frames)):
        if ImageChops.difference(frames[i - 1], frames[i]).getbbox() is None:
            run += 1
        else:
            close(start, run)
            run, start = 1, i
    close(start, run)
    report_note(f"R4 longest identical run: {worst[0]} frame(s) from frame {worst[1]}")


def check_seam(frames, args, ok, bad):
    if len(frames) < 3:
        bad("R6 a loop needs at least 3 frames")
        return
    steps = sorted(mean_diff(frames[i - 1], frames[i]) for i in range(1, len(frames)))
    ref, seam = steps[len(steps) // 2], mean_diff(frames[-1], frames[0])
    if seam == 0:
        bad("R6 the last frame repeats frame 0: drop one of them, or the loop holds a frame and hitches")
    elif seam > 2 * ref + 0.05:
        bad(f"R6 seam jump: last->0 changes {seam:.3f}, {seam / ref if ref else 0:.1f}x the typical step between "
            f"frames ({ref:.3f}). Match both ends and the easing at the seam (F5)")
    else:
        ok(f"R6 seam {seam:.3f} vs typical step {ref:.3f}")


def sheets(frames, args, out):
    from PIL import Image, ImageDraw
    w, h = frames[0].size
    onion = Image.new("RGBA", (w, h), CREAM + (255,))
    for f in frames:
        a = f.getchannel("A").point(lambda v: v * 30 // 100)
        layer = f.copy()
        layer.putalpha(a)
        onion.alpha_composite(layer)
    onion.convert("RGB").save(out / "onion.png")
    keys = [int(k) for k in (args.keys or "").split(",") if k.strip()] or [0, len(frames) // 2, len(frames) - 1]
    keys = [k for k in keys if 0 <= k < len(frames)]
    th = 360
    tw = max(1, round(w * th / h))
    sheet = Image.new("RGB", (tw * len(keys), th + 28), CREAM)
    d = ImageDraw.Draw(sheet)
    for i, k in enumerate(keys):
        tile = Image.new("RGBA", (w, h), CREAM + (255,))
        tile.alpha_composite(frames[k])
        sheet.paste(tile.convert("RGB").resize((tw, th)), (i * tw, 28))
        d.text((i * tw + 6, 6), f"frame {k}", fill=(0x1C, 0x14, 0x21))
    sheet.save(out / "keys.png")


def check_tracks(frames, args, ok, bad):
    t = json.loads(Path(args.tracks).read_text(encoding="utf8"))
    pts, n = t.get("points") or {}, len(frames)
    for name, series in pts.items():
        if len(series) != n:
            bad(f"tracks: {name} has {len(series)} positions for {n} frames")
    w, h = frames[0].size
    gaps = []
    for j in t.get("joints") or []:
        for f, xy in enumerate(pts.get(j) or []):
            if xy is None or f >= n:
                continue
            x, y = round(xy[0]), round(xy[1])
            a = frames[f].getpixel((x, y))[3] if 0 <= x < w and 0 <= y < h else 0
            if a < args.alpha:
                gaps.append((j, f, a))
    if gaps:
        shown = ", ".join(f"{j}@{f} (alpha {a})" for j, f, a in gaps[:8])
        bad(f"R5 joint gap in {len(gaps)} joint-frame(s): {shown}. Widen the round overlap in VectorCraft (F2)")
    elif t.get("joints"):
        ok(f"R5 joints {', '.join(t['joints'])}: alpha >= {args.alpha} in every frame")
    for foot, ss in (t.get("contacts") or {}).items():
        series = pts.get(foot) or []
        for a, b in ss:
            seen = [(f, series[f]) for f in range(a, min(b, n - 1) + 1) if f < len(series) and series[f] is not None]
            if len(seen) < 2:
                continue
            f0, (x0, y0) = seen[0]
            drift = max(((x + args.travel * (f - f0) - x0) ** 2 + (y - y0) ** 2) ** 0.5 for f, (x, y) in seen)
            line = f"R3 {foot} stance {a}-{b}: moves {drift:.2f} px on screen (most {args.slip})"
            if drift > args.slip:
                bad(line + ". Set root travel or plane speed to stride_px / frames_per_step, or re-key the IK target (F1)")
            else:
                ok(line)
    hip = t.get("hip")
    if hip:
        ys = [p[1] for p in pts.get(hip) or [] if p is not None]
        if len(ys) >= 4:
            lows = sum(1 for i in range(len(ys)) if ys[i] > ys[i - 1] and ys[i] >= ys[(i + 1) % len(ys)])
            highs = sum(1 for i in range(len(ys)) if ys[i] < ys[i - 1] and ys[i] <= ys[(i + 1) % len(ys)])
            line = f"R7 hip {hip}: {lows} low(s) and {highs} high(s) per cycle (y grows downwards)"
            if args.walk and (lows, highs) != (2, 2):
                bad(line + ": a walk cycle has two of each, one per step (E3)")
            else:
                ok(line)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("seq")
    ap.add_argument("--out", required=True)
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--hold", action="append")
    ap.add_argument("--max-freeze", type=int, default=8)
    ap.add_argument("--keys", default="")
    ap.add_argument("--tracks")
    ap.add_argument("--travel", type=float, default=0.0)
    ap.add_argument("--slip", type=float, default=1.0)
    ap.add_argument("--alpha", type=int, default=250)
    ap.add_argument("--walk", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    repo = Path(__file__).resolve().parent.parent
    if out.resolve().is_relative_to(repo) or Path(args.seq).resolve().is_relative_to(repo):
        sys.exit("the sequence and --out stay outside the repository (rules/PIPELINE.md §5)")
    out.mkdir(parents=True, exist_ok=True)
    report, fails = [], []
    ok = lambda m: report.append("ok    " + m)

    def bad(m):
        fails.append(m)
        report.append("FAIL  " + m)

    files, frames = load(args.seq)
    report.append(f"{len(frames)} frames from {files[0].name} to {files[-1].name}, {frames[0].size[0]}x{frames[0].size[1]}")
    if any(f.mode != "RGBA" for f in frames):
        bad("not every frame is RGBA: export with background false (skill §1)")
        frames = [f.convert("RGBA") for f in frames]
    if len({f.size for f in frames}) > 1:
        bad("frames differ in size")
    else:
        check_freeze(frames, args, ok, bad, lambda m: report.append("note  " + m))
        if args.loop:
            check_seam(frames, args, ok, bad)
        sheets(frames, args, out)
        report.append("look  onion.png (arcs smooth, no jumps) and keys.png (R2); the eye judges these")
        if args.tracks:
            check_tracks(frames, args, ok, bad)
    report.append("PASS" if not fails else f"FAIL: {len(fails)} check(s)")
    (out / "report.txt").write_text("\n".join(report) + "\n", encoding="utf8")
    print("\n".join(report))
    print(f"written to {out}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
