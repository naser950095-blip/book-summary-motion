#!/usr/bin/env python3
"""Check a book's palette before its style frames are approved: stages/03-style-frames/STAGE.md and
rules/STYLE-GUIDE.md §1. A book may change the values of the series colour tokens, never add tokens, and must
pass the same contrast rules. A generic tool like motion_check.py, not scene code: the palette file and the
report stay outside the repository. Standard library only.

  python3 tools/palette_check.py --palette /outside/the/repo/<book>/style-frames/palette.json \
      --out /outside/the/repo/<book>/style-frames/palette-report.md
  python3 tools/palette_check.py --out /tmp/series      # the series default palette, no overrides

  --palette  JSON {"tokens": {"hub_dark": "#0B0A14", ...}}: only the tokens the book changes. A gradient token
             takes a list of two values. Unknown token names are refused.
Reads the default values and the contrast table from rules/DESIGN-SYSTEM.md §1, and recomputes every row with
the book's values:
  text rows marked allowed   ≥ 4.5:1, or ≥ 3:1 where the row says large titles only (WCAG 1.4.3)
  icon table                 ≥ 3:1 where the default table passes (WCAG 1.4.11)
  dark surfaces              colour difference between every two of hub_dark, night_alert_grid and
                             deep_metaphor_navy ≥ 10 (CIE76), so a surface change reads as a change of mode
Rows marked forbidden stay forbidden and are only listed. Writes report.md; exit code 1 on any failure.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIM = "#0A0514"
DARK_SURFACES = ("hub_dark", "night_alert_grid", "deep_metaphor_navy")
MIN_SURFACE_DE = 10.0


def die(msg):
    sys.exit("palette_check: " + msg)


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def lab(rgb):
    r, g, b = (lin(c) for c in rgb)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda v: v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def blend(top, alpha, under):
    return tuple(t * alpha + u * (1 - alpha) for t, u in zip(top, under))


def parse_defaults(ds):
    toks = {}
    for m in re.finditer(r"^\| `([a-z_]+)` \| `(#[0-9A-Fa-f]{6})`(?: ← `(#[0-9A-Fa-f]{6})`)?", ds, re.M):
        toks[m.group(1)] = [m.group(2)] + ([m.group(3)] if m.group(3) else [])
    return toks


def parse_text_rows(ds):
    sec = ds.split("### التباين المحسوب (WCAG)")[1].split("النتيجة العملية")[0]
    rows = []
    for m in re.finditer(r"^\| `([a-z_]+)` \| ([^|]+?) \| ([0-9.]+) \| ([^|]+?) \|", sec, re.M):
        rows.append(dict(fg=m.group(1), bg=m.group(2).strip(), verdict=m.group(4).strip()))
    if not rows:
        die("contrast table not found in rules/DESIGN-SYSTEM.md §1")
    return rows


def parse_icon_rows(ds):
    sec = ds.split("الأيقونة عنصر غير نصي")[1].split("الأيقونة الملونة على الكريمي")[0]
    rows = []
    for m in re.finditer(r"^\| `([a-z_]+)` \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", sec, re.M):
        for bg, cell in zip(("hub_dark", "daylight_cream", "card_white"), m.groups()[1:]):
            rows.append(dict(fg=m.group(1), bg=bg, default_ok="✗" not in cell))
    return rows


def background(cell, t):
    """A table cell is a token in backticks, or a scrim at N% over the dark or the cream surface."""
    m = re.fullmatch(r"`([a-z_]+)`", cell)
    if m:
        return t[m.group(1)][0], m.group(1)
    m = re.fullmatch(r"تعتيم (\d+)% فوق (الداكن|الكريمي)", cell)
    if m:
        under = "hub_dark" if m.group(2) == "الداكن" else "daylight_cream"
        return blend(hex_rgb(SCRIM), int(m.group(1)) / 100, hex_rgb(t[under][0])), f"scrim {m.group(1)}% over {under}"
    die(f"unreadable background cell in the contrast table: {cell}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--palette")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out)
    paths = [out] + ([Path(args.palette)] if args.palette else [])
    if any(p.resolve().is_relative_to(REPO) for p in paths):
        die("the palette file and --out stay outside the repository (stages/03-style-frames/STAGE.md)")
    ds = (REPO / "rules" / "DESIGN-SYSTEM.md").read_text(encoding="utf-8")
    t = parse_defaults(ds)
    changed = {}
    if args.palette:
        data = json.loads(Path(args.palette).read_text(encoding="utf-8"))
        for k, v in data.get("tokens", {}).items():
            if k not in t:
                die(f"{k} is not a series colour token: a book changes values, it never adds tokens (rules/STYLE-GUIDE.md §1)")
            v = v if isinstance(v, list) else [v]
            if len(v) != len(t[k]) or not all(re.fullmatch(r"#[0-9A-Fa-f]{6}", x) for x in v):
                die(f"{k}: give {len(t[k])} #RRGGBB value(s)")
            changed[k] = v
        t.update(changed)
    report, fails = [], []

    report.append("## Text on surface (WCAG 1.4.3)\n\n| text | background | ratio | rule | result |\n|---|---|---|---|---|")
    for r in parse_text_rows(ds):
        bg, bg_name = background(r["bg"], t)
        bg = hex_rgb(bg) if isinstance(bg, str) else bg
        val = ratio(hex_rgb(t[r["fg"]][0]), bg)
        if "ممنوع" in r["verdict"]:
            rule, res = "forbidden as text", "listed"
        else:
            need = 3.0 if ("كبير" in r["verdict"] or "كبيرة" in r["verdict"]) else 4.5
            rule, res = f"≥ {need}", "ok" if val >= need else "FAIL"
            if res == "FAIL":
                fails.append(f"{r['fg']} on {bg_name}: {val:.2f} < {need}")
        report.append(f"| {r['fg']} | {bg_name} | {val:.2f} | {rule} | {res} |")

    report.append("\n## Icons (WCAG 1.4.11)\n\n| icon | background | ratio | result |\n|---|---|---|---|")
    for r in parse_icon_rows(ds):
        val = ratio(hex_rgb(t[r["fg"]][0]), hex_rgb(t[r["bg"]][0]))
        res = ("ok" if val >= 3 else "FAIL") if r["default_ok"] else "not used (✗ in the series table)"
        if res == "FAIL":
            fails.append(f"icon {r['fg']} on {r['bg']}: {val:.2f} < 3")
        report.append(f"| {r['fg']} | {r['bg']} | {val:.2f} | {res} |")

    report.append(f"\n## Dark surfaces apart (CIE76 ≥ {MIN_SURFACE_DE:g})\n\n| surfaces | ΔE | result |\n|---|---|---|")
    for i, a in enumerate(DARK_SURFACES):
        for b in DARK_SURFACES[i + 1:]:
            de = math.dist(lab(hex_rgb(t[a][0])), lab(hex_rgb(t[b][0])))
            res = "ok" if de >= MIN_SURFACE_DE else "FAIL"
            if res == "FAIL":
                fails.append(f"{a} and {b} are too close: ΔE {de:.1f} < {MIN_SURFACE_DE:g}")
            report.append(f"| {a} / {b} | {de:.1f} | {res} |")

    head = ["# Palette check", "", "Changed tokens: " + (", ".join(f"`{k}` {'/'.join(v)}" for k, v in changed.items()) or "none (series default)"),
            "", f"Result: {'PASS' if not fails else 'FAIL'}", ""] + [f"- FAIL {f}" for f in fails] + [""]
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(head + report) + "\n", encoding="utf-8")
    print("\n".join(head))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
