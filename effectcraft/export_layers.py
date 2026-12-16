#!/usr/bin/env python3
"""Export scene-1 elements as separate transparent PNG layers for EffectCraft."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scenes", "scene1"))
import render_scene1 as B
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "layers")
os.makedirs(OUT, exist_ok=True)
manifest = []

def save(name, img, cx, cy, base_scale=1.0, rot=0.0, z=0):
    path = os.path.join(OUT, name + ".png")
    img.save(path)
    manifest.append({
        "name": name, "file": path, "cx": cx, "cy": cy,
        "w": img.width / B.SS, "h": img.height / B.SS,
        "base_scale": base_scale, "rot": rot, "z": z,
    })
    print(name, img.size)

def text_layer(name, s, size, color, cx, cy, w=1200, h=200, z=-120):
    lay = B.layer(w, h); d = ImageDraw.Draw(lay)
    B.txt(d, w/2, h/2, s, B.F_BLACK(size), color)
    save(name, lay, cx, cy, z=z)

def bg_layer(name, top, bottom, scribble_color=None, seed=3):
    img = B.canvas(top, bottom).convert("RGBA")
    if scribble_color:
        d = ImageDraw.Draw(img, "RGBA")
        B.scribbles(d, 2.0, color=scribble_color, seed=seed)
    save(name, img, 960, 540, z=320)

# ---- backgrounds ----
bg_layer("bg_dark", (26,12,48), B.HUB, (52,36,82))
bg_layer("bg_cream", (250,238,220), B.CREAM)
bg_layer("bg_twilight", (74,34,109), (20,10,38), (96,62,140), seed=8)

# ---- beat 1 ----
save("ribbon_title", B.ribbon("فن اللامبالاة", B.YEL, B.INK, 36), 505, 150, rot=3, z=-140)
text_layer("t1_line1", "المشكلة ليست", 86, B.WHITE, 505, 380, 860, 170)
text_layer("t1_line2", "أنك تهتم", 86, B.WHITE, 505, 518, 860, 170)
text_layer("t1_line3", "كثيرًا", 104, B.YEL, 505, 656, 860, 170)
lay = B.layer(460, 40); d = ImageDraw.Draw(lay); B.line(d, [(20,20),(440,20)], B.CORAL, 10)
save("t1_underline", lay, 505, 690, z=-130)
lay = B.layer(760, 90); d = ImageDraw.Draw(lay)
B.txt(d, 380, 45, "طيب، أين المشكلة إذن؟", B.F_XBS(42), (214,198,235))
save("t1_question", lay, 505, 772, z=-120)
lay = B.layer(420, 70); d = ImageDraw.Draw(lay)
B.txt(d, 210, 35, "طاقتك تنزف", B.F_XBS(36), B.CORAL)
save("t1_battery_label", lay, 505, 828, z=-120)
for nm, lvl in (("t1_battery_full", 0.82), ("t1_battery_low", 0.16)):
    lay = B.layer(260, 90); d = ImageDraw.Draw(lay); B.battery_meter(d, 125, 45, lvl)
    save(nm, lay, 505, 895, base_scale=1.45, z=-110)
save("char_over", B.character("overwhelmed"), 1465, 538, base_scale=0.92, z=0)
for i, (label, kind, bg, badge, x, y, rot) in enumerate(B.CARDS):
    save(f"card{i+1}", B.card(label, kind, bg, badge or None), x, y,
         base_scale=0.72, rot=rot, z=60 - i*25)

# ---- beat 2 (over dimmed beat 1) ----
text_layer("t2_line1", "بل تهتم", 96, B.WHITE, 1040, 350, 1400, 200, z=-160)
lay = B.layer(120, 160); d = ImageDraw.Draw(lay)
B.line(d, [(60,10),(60,100)], B.YEL, 11)
B.poly(d, [(32,96),(88,96),(60,140)], B.YEL)
save("t2_arrow", lay, 1040, 500, z=-160)
text_layer("t2_line2", "بالأشياء الخاطئة", 118, B.CORAL, 1040, 665, 1500, 220, z=-160)
lay = B.layer(760, 40); d = ImageDraw.Draw(lay); B.line(d, [(20,20),(740,20)], B.YEL, 10)
save("t2_underline", lay, 1040, 752, z=-150)
save("ribbon_choose", B.ribbon("اختر ما يستحق اهتمامك", B.YEL, B.INK, 38), 1040, 880, rot=-2, z=-150)

# ---- beat 3 ----
save("ribbon_resources", B.ribbon("مواردك محدودة", B.PUR, B.WHITE, 38), 960, 128, rot=2, z=-140)
text_layer("t3_title", "لا تستطيع منحها لكل شيء", 72, B.INK, 960, 248, 1500, 150)
res = [("وقتك","clock",0.6,B.CORAL,1410),("طاقتك","battery",0.4,B.ORNG,960),("انتباهك","target",0.8,B.TEAL,510)]
for i, (label, kind, lvl, col, x) in enumerate(res):
    save(f"res{i+1}", B.resource_card(label, kind, lvl, col), x, 620,
         rot=(-2,0,2)[i], z=40 - i*30)
lay = B.layer(1300, 100); d = ImageDraw.Draw(lay)
B.txt(d, 650, 50, "كل نعم لشيء، هي لا لشيء آخر", B.F_XBS(46), (96,64,120))
save("t3_bottom", lay, 960, 952, z=-120)

# ---- beat 4 ----
save("book", B.book_card(), 560, 545, rot=3, z=-40)
save("char_calm", B.character("calm"), 1435, 600, base_scale=0.88, z=0)
for i, (x, y) in enumerate(((1205,540),(1670,520),(1435,905))):
    lay = B.layer(110, 110); d = ImageDraw.Draw(lay)
    B.ell(d, [8,8,102,102], fill=B.GRN+(255,), outline=B.WHITE+(255,), width=5)
    B.line(d, [(32,57),(50,75),(80,36)], B.WHITE, 11)
    save(f"check{i+1}", lay, x, y, z=-80)
text_layer("t4_line1", "ما الذي يستحق", 84, B.WHITE, 1400, 205, 900, 170, z=-140)
text_layer("t4_line2", "اهتمامك فعلًا؟", 96, B.YEL, 1400, 330, 900, 190, z=-140)
save("ribbon_next", B.ribbon("المشهد التالي: الألم جزء من الحياة", B.YEL, B.INK, 34),
     960, 985, rot=-1.5, z=-140)

json.dump(manifest, open(os.path.join(OUT, "manifest.json"), "w"), ensure_ascii=False, indent=1)
print("layers:", len(manifest))
