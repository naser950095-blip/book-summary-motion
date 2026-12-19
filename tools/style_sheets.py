#!/usr/bin/env python3
"""Draw the style guide's reference sheets from the values in the docs, so the pictures never drift from them:
rules/STYLE-GUIDE.md §8. A generic tool like motion_check.py, not scene code: the fonts and every output stay
outside the repository. Needs Pillow with libraqm.

  python3 tools/style_sheets.py --fonts /outside/the/repo/fonts --out /outside/the/repo/style-sheets

  --fonts  a folder with the two locked font files named as in rules/ARABIC-TYPOGRAPHY.md §2
           (Cairo[slnt,wght].ttf and ReadexPro[HEXP,wght].ttf). Their SHA-256 must match the doc.
  --out    where the sheets go (created if missing).

Reads:
  rules/DESIGN-SYSTEM.md      colours (§1), shadow tokens and colours (§5), grid and safe margins (§7)
  rules/ARABIC-TYPOGRAPHY.md  font hashes (§2) and size tokens (§3)
Writes, at 1920x1080:
  grid.png                   transparent overlay: safe margins, 12 columns, thirds, caution zone. Lay it over any frame.
  type-dark.png, type-light.png   the five size tokens with their family, weight and line height, on hub_dark and daylight_cream
  shadows.png                the shadow tokens on both surfaces, cast down-right from the one key light
  palette.png                every colour token with its hex
Exit code 1 if a value can't be read from the docs or a font hash does not match.
"""
import argparse
import hashlib
import math
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, features

REPO = Path(__file__).resolve().parent.parent
W, H = 1920, 1080
FONT_FILES = {"Cairo": "Cairo[slnt,wght].ttf", "Readex Pro": "ReadexPro[HEXP,wght].ttf"}
SAMPLE = {
    "t-display": "اختر ما يستحق",
    "t-quote": "ما الذي تستحق أن تتألم من أجله؟",
    "t-body": "كل اختيار يعني أن تتخلى عن شيء آخر",
    "t-label": "القيم الثلاث",
    "t-min": "مارك مانسون، 2016",
}


def die(msg):
    sys.exit("style_sheets: " + msg)


def read(name):
    return (REPO / "rules" / name).read_text(encoding="utf-8")


def parse_colours(ds):
    cols = {}
    for m in re.finditer(r"^\| `([a-z_]+)` \| `(#[0-9A-Fa-f]{6})`(?: ← `(#[0-9A-Fa-f]{6})`)?", ds, re.M):
        cols[m.group(1)] = (m.group(2), m.group(3))
    for need in ("hub_dark", "daylight_cream", "ink_dark", "ink_light", "card_white", "signature_yellow", "node_purple"):
        if need not in cols:
            die(f"colour {need} not found in rules/DESIGN-SYSTEM.md §1")
    return cols


def parse_shadows(ds):
    toks = {}
    for m in re.finditer(r"^\| `(shadow-[a-z]+)` \| [^|]+\| (\d+) px \| (\d+) px \| (\d+)% \|", ds, re.M):
        toks[m.group(1)] = dict(d=int(m.group(2)), soft=int(m.group(3)), alpha=int(m.group(4)) / 100)
    cols = dict(re.findall(r"`(shadow_[a-z]+)` `(#[0-9A-Fa-f]{6})`", ds))
    if set(toks) != {"shadow-contact", "shadow-near", "shadow-far"} or set(cols) != {"shadow_dark", "shadow_warm"}:
        die("shadow tokens or shadow colours not found in rules/DESIGN-SYSTEM.md §5")
    return toks, cols


def parse_grid(ds):
    m1 = re.search(r"(\d+) px يمينًا ويسارًا، و(\d+) px أعلى وأسفل", ds)
    m2 = re.search(r"(\d+) عمودًا بعرض (\d+) px وفاصل (\d+) px", ds)
    m3 = re.search(r"منطقة الحذر أسفل الإطار \| y من (\d+) إلى (\d+)", ds)
    if not (m1 and m2 and m3):
        die("grid values not found in rules/DESIGN-SYSTEM.md §7")
    g = dict(mx=int(m1.group(1)), my=int(m1.group(2)), n=int(m2.group(1)), col=int(m2.group(2)),
             gut=int(m2.group(3)), caution=int(m3.group(1)))
    if g["n"] * g["col"] + (g["n"] - 1) * g["gut"] != W - 2 * g["mx"]:
        die("grid columns do not fill the width between the margins (rules/DESIGN-SYSTEM.md §7)")
    return g


def parse_type(at):
    toks = {}
    for m in re.finditer(r"^\| `(t-[a-z]+)` \| [^|]+\| (\d+) px \| \d+ px \| (Cairo|Readex Pro) (\d+) \| ([0-9.]+) \|", at, re.M):
        toks[m.group(1)] = dict(size=int(m.group(2)), family=m.group(3), weight=int(m.group(4)), lh=float(m.group(5)))
    hashes = dict(re.findall(r"(Cairo|Readex Pro): SHA-256 `([0-9a-f]{64})`", at))
    if set(toks) != set(SAMPLE) or set(hashes) != set(FONT_FILES):
        die("size tokens or font hashes not found in rules/ARABIC-TYPOGRAPHY.md §2–§3")
    return toks, hashes


def rgb(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def font(fonts_dir, family, size, weight):
    f = ImageFont.truetype(str(fonts_dir / FONT_FILES[family]), size, layout_engine=ImageFont.Layout.RAQM)
    axes = [a["name"] for a in f.get_variation_axes()]
    # read the axis order from the file (rules/ARABIC-TYPOGRAPHY.md §2 rule 6): weight set, the other axis at 0
    f.set_variation_by_axes([weight if n == b"Weight" else 0 for n in axes])
    return f


def text_rtl(d, xy_right_baseline, s, f, fill):
    d.text(xy_right_baseline, s, font=f, fill=fill, anchor="rs", direction="rtl", language="ar")


def sheet_grid(g):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cyan, mag, red = (0, 200, 255, 70), (255, 0, 160, 160), (255, 60, 60, 60)
    x = W - g["mx"]
    for i in range(g["n"]):  # columns counted from the right (RTL)
        d.rectangle([x - g["col"], g["my"], x - 1, H - g["my"] - 1], fill=cyan)
        x -= g["col"] + g["gut"]
    d.rectangle([0, g["caution"], W - 1, H - g["my"] - 1], fill=red)
    d.rectangle([g["mx"], g["my"], W - g["mx"] - 1, H - g["my"] - 1], outline=mag, width=3)
    for t in (W / 3, 2 * W / 3):
        d.line([(t, 0), (t, H)], fill=mag, width=2)
    for t in (H / 3, 2 * H / 3):
        d.line([(0, t), (W, t)], fill=mag, width=2)
    return im


def sheet_type(fonts_dir, toks, cols, dark):
    bg = cols["hub_dark"][0] if dark else cols["daylight_cream"][0]
    ink = cols["ink_light"][0] if dark else cols["ink_dark"][0]
    key = cols["signature_yellow"][0] if dark else cols["node_purple"][0]
    im = Image.new("RGBA", (W, H), rgb(bg))
    d = ImageDraw.Draw(im)
    lab = font(fonts_dir, "Readex Pro", 28, 400)
    y = 150
    for name in SAMPLE:
        t = toks[name]
        f = font(fonts_dir, t["family"], t["size"], t["weight"])
        text_rtl(d, (W - 96, y), SAMPLE[name], f, rgb(key if name == "t-display" else ink))
        d.text((96, y), f"{name}  {t['size']}px  {t['family']} {t['weight']}  lh {t['lh']}", font=lab,
               fill=rgb(ink, 170), anchor="ls")
        y += int(t["size"] * t["lh"]) + 70
    return im


def sheet_shadows(toks, scols, cols):
    im = Image.new("RGBA", (W, H), rgb(cols["daylight_cream"][0]))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W // 2 - 1, H], fill=rgb(cols["hub_dark"][0]))
    card = rgb(cols["card_white"][0])
    for half, scol in ((0, scols["shadow_dark"]), (1, scols["shadow_warm"])):
        for i, name in enumerate(("shadow-contact", "shadow-near", "shadow-far")):
            t = toks[name]
            x0, y0 = half * W // 2 + 90 + i * 270, 380
            box = [x0, y0, x0 + 190, y0 + 250]
            off = t["d"] * math.cos(math.radians(45))  # down-right from the top-left key light (§5.1)
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).rounded_rectangle([box[0] + off, box[1] + off, box[2] + off, box[3] + off], 26,
                                                 fill=rgb(scol, int(255 * t["alpha"])))
            # softness read as a CSS blur radius, which is about two Gaussian sigmas; blur premultiplied
            sh = sh.convert("RGBa").filter(ImageFilter.GaussianBlur(t["soft"] / 2)).convert("RGBA")
            im.alpha_composite(sh)
            ImageDraw.Draw(im).rounded_rectangle(box, 26, fill=card)
            ImageDraw.Draw(im).text((x0, y0 + 300), name, fill=rgb("#FFFFFF" if half == 0 else "#1C1421"))
    return im


def sheet_palette(cols):
    im = Image.new("RGBA", (W, H), (128, 128, 128, 255))
    d = ImageDraw.Draw(im)
    names = list(cols)
    per_row = 6
    for i, n in enumerate(names):
        a, b = cols[n]
        x0, y0 = 60 + (i % per_row) * 305, 60 + (i // per_row) * 250
        if b:
            top, bot = rgb(a), rgb(b)
            for yy in range(170):
                k = yy / 169
                d.line([(x0, y0 + yy), (x0 + 280, y0 + yy)],
                       fill=tuple(int(top[j] + (bot[j] - top[j]) * k) for j in range(3)))
        else:
            d.rectangle([x0, y0, x0 + 280, y0 + 169], fill=rgb(a))
        d.text((x0, y0 + 180), n, fill=(0, 0, 0))
        d.text((x0, y0 + 198), a + (" -> " + b if b else ""), fill=(0, 0, 0))
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fonts", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    fonts_dir, out = Path(args.fonts), Path(args.out)
    if out.resolve().is_relative_to(REPO) or fonts_dir.resolve().is_relative_to(REPO):
        die("the fonts and --out stay outside the repository (rules/ARABIC-TYPOGRAPHY.md §2, README)")
    if not features.check("raqm"):
        die("Pillow without libraqm: Arabic would come out unshaped (rules/ARABIC-TYPOGRAPHY.md §1)")
    ds, at = read("DESIGN-SYSTEM.md"), read("ARABIC-TYPOGRAPHY.md")
    cols, (stoks, scols), grid = parse_colours(ds), parse_shadows(ds), parse_grid(ds)
    ttoks, hashes = parse_type(at)
    for fam, fn in FONT_FILES.items():
        p = fonts_dir / fn
        if not p.is_file():
            die(f"{p} not found")
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        if got != hashes[fam]:
            die(f"{fn}: SHA-256 {got} does not match the locked file in rules/ARABIC-TYPOGRAPHY.md §2")
    out.mkdir(parents=True, exist_ok=True)
    sheet_grid(grid).save(out / "grid.png")
    sheet_type(fonts_dir, ttoks, cols, True).save(out / "type-dark.png")
    sheet_type(fonts_dir, ttoks, cols, False).save(out / "type-light.png")
    sheet_shadows(stoks, scols, cols).save(out / "shadows.png")
    sheet_palette(cols).save(out / "palette.png")
    print(f"wrote 5 sheets to {out}")


if __name__ == "__main__":
    main()
