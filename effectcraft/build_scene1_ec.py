#!/usr/bin/env python3
"""Build scene 1 as a layered 2.5D EffectCraft composition (1280x720 test)."""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(HERE, "effectcraft-0.26.0-linux-x86_64/bin/effectcraft-cli")
LAYERS = {m["name"]: m for m in json.load(open(os.path.join(HERE, "layers/manifest.json")))}
K = 1280 / 1920          # scene px -> comp px
ZOOM = 1244.44           # 35mm camera zoom at 720p
cmds = []
def C(command, **params): cmds.append({"command": command, "params": params})

C("comp.new", name="Scene1-25D", width=1280, height=720, frameRate=30,
  duration=16, background="#0F071C", renderer="classic3D")
C("comp.setSwitch", switch="motionBlur", value=True)

GROUPS = [
    ["bg_dark","ribbon_title","t1_line1","t1_line2","t1_line3","t1_underline",
     "t1_question","t1_battery_label","t1_battery_full","t1_battery_low","char_over",
     "card1","card2","card3","card4","card5","card6"],
    None,  # scrim solid created here, between beat1 and beat2 text
    ["t2_line1","t2_arrow","t2_line2","t2_underline","ribbon_choose"],
    ["bg_cream","ribbon_resources","t3_title","res1","res2","res3","t3_bottom"],
    ["bg_twilight","book","char_calm","check1","check2","check3",
     "t4_line1","t4_line2","ribbon_next"],
]
for g in GROUPS:
    if g is None:
        C("layer.newSolid", name="scrim", color="#0A0514", width=1280, height=720)
        continue
    C("file.import", paths=[LAYERS[n]["file"] for n in g], addToComp=True)
    for n in g:
        C("layer.rename", layer=n + ".png", name=n)

ALL = [n for g in GROUPS if g for n in g] + ["scrim"]
C("layer.setSwitch", layers=ALL, switch="threeD", value=True)
C("layer.setSwitch", layers=ALL, switch="motionBlur", value=True)

Z_OVERRIDE = {
    "ribbon_title": -95, "t1_line1": -85, "t1_line2": -85, "t1_line3": -90,
    "t1_underline": -88, "t1_question": -80, "t1_battery_label": -80,
    "t1_battery_full": -75, "t1_battery_low": -75,
    "card1": -15, "card2": -25, "card3": -35, "card4": -45, "card5": -55, "card6": -65,
    "t2_line1": -150, "t2_arrow": -150, "t2_line2": -155, "t2_underline": -148,
    "ribbon_choose": -145,
    "ribbon_resources": -95, "t3_title": -90, "res1": -25, "res2": -45, "res3": -65,
    "t3_bottom": -85,
    "book": -45, "check1": -85, "check2": -85, "check3": -85,
    "t4_line1": -100, "t4_line2": -105, "ribbon_next": -95,
}
def z_of(name):
    return Z_OVERRIDE.get(name, LAYERS[name]["z"])

def pos(name, dx=0, dy=0):
    m = LAYERS[name]; z = z_of(name)
    x, y = (m["cx"] + dx) * K, (m["cy"] + dy) * K
    f = (ZOOM + z) / ZOOM
    return [640 + (x - 640) * f, 360 + (y - 360) * f, z]

def scale(name, factor=1.0):
    m = LAYERS[name]
    s = 44.444 * m["base_scale"] * factor * (ZOOM + z_of(name)) / ZOOM
    return [s, s, s]

def key(name, path, t, value):
    C("prop.addKey", layer=name, path=path, time=t, timeBase="comp", value=value)

def place(name, t=0):
    key(name, "transform/position", t, pos(name))
    key(name, "transform/scale", t, scale(name))
    if LAYERS[name]["rot"]:
        key(name, "transform/rotation", t, -LAYERS[name]["rot"])

def fade(name, t0, t1, v0=0, v1=100):
    key(name, "transform/opacity", t0, v0)
    key(name, "transform/opacity", t1, v1)

def pop(name, t0, dur=0.45):
    place(name, t0)
    fade(name, t0, t0 + 0.22)
    key(name, "transform/scale", t0, scale(name, 0.55))
    key(name, "transform/scale", t0 + dur * 0.7, scale(name, 1.09))
    key(name, "transform/scale", t0 + dur, scale(name, 1.0))

def slide_in(name, t0, dx=-70, dy=0, dur=0.55):
    fade(name, t0, t0 + dur * 0.8)
    key(name, "transform/position", t0, pos(name, dx, dy))
    key(name, "transform/position", t0 + dur, pos(name))
    key(name, "transform/scale", t0, scale(name))
    if LAYERS[name]["rot"]:
        key(name, "transform/rotation", t0, -LAYERS[name]["rot"])

def trim(name, tin, tout):
    C("layer.timing", layers=[name], **{"in": tin, "out": tout})

# ---------- beat 1 ----------
for n in GROUPS[0]: trim(n, 0, 8.0)
slide_in("ribbon_title", 0.1, dy=-50)
slide_in("t1_line1", 0.5, dx=-80); slide_in("t1_line2", 1.15, dx=-80)
pop("t1_line3", 1.8)
fade("t1_underline", 2.3, 2.9); place("t1_underline", 2.3)
key("t1_underline", "transform/scale", 2.3, scale("t1_underline", 0.15))
key("t1_underline", "transform/scale", 2.9, scale("t1_underline", 1.0))
fade("t1_question", 2.6, 3.2); place("t1_question", 2.6)
fade("t1_battery_label", 0.45, 0.9); place("t1_battery_label", 0.45)
place("t1_battery_full", 0.45); fade("t1_battery_full", 0.45, 0.8)
fade("t1_battery_full", 3.7, 4.0, 100, 0)
place("t1_battery_low", 3.7); fade("t1_battery_low", 3.7, 4.0)
slide_in("char_over", 0.0, dy=130, dur=0.6)
for i, t in enumerate((0.9, 1.7, 2.5, 3.3, 4.1)):
    key("char_over", "transform/position", t, pos("char_over", dy=(-6 if i % 2 else 5)))
for i in range(6):
    n = f"card{i+1}"; t0 = 0.55 + i * 0.34
    pop(n, t0)
    for j, t in enumerate((t0 + 1.1, t0 + 2.2, t0 + 3.3)):
        if t < 7.9:
            key(n, "transform/position", t, pos(n, dy=(-9 if j % 2 == 0 else 7)))

# ---------- beat 2: dim scrim + phrase ----------
trim("scrim", 4.2, 8.0)
key("scrim", "transform/position", 4.2, [640, 360, -110])
key("scrim", "transform/scale", 4.2, [112, 112, 112])
fade("scrim", 4.2, 4.75, 0, 88)
for n in GROUPS[2]: trim(n, 4.2, 8.0)
slide_in("t2_line1", 4.55, dy=46)
fade("t2_arrow", 5.05, 5.45); place("t2_arrow", 5.05)
for i, t in enumerate((5.6, 6.2, 6.8)):
    key("t2_arrow", "transform/position", t, pos("t2_arrow", dy=(-8 if i % 2 else 8)))
pop("t2_line2", 5.35, dur=0.65)
fade("t2_underline", 6.15, 6.7); place("t2_underline", 6.15)
key("t2_underline", "transform/scale", 6.15, scale("t2_underline", 0.15))
key("t2_underline", "transform/scale", 6.7, scale("t2_underline", 1.0))
pop("ribbon_choose", 6.45)

# crossfade beat1+2 out (bg_cream sits behind bg_dark in 3D sort)
for n in GROUPS[0] + ["scrim"] + GROUPS[2]:
    v = 88 if n == "scrim" else (0 if n == "t1_battery_full" else 100)
    key(n, "transform/opacity", 7.4, v)
    key(n, "transform/opacity", 7.95, 0)

# ---------- beat 3: cream resources (whip-slide transition) ----------
for n in GROUPS[3]: trim(n, 7.4, 12.2)
slide_in("bg_cream", 7.4, dx=260, dur=0.6)     # fast slide = whip feel + motion blur
fade("bg_cream", 7.4, 7.75)
pop("ribbon_resources", 7.7)
slide_in("t3_title", 7.9, dy=40)
for i in range(3):
    pop(f"res{i+1}", 8.55 + i * 0.5, dur=0.55)
fade("t3_bottom", 10.35, 10.95); place("t3_bottom", 10.35)

for n in GROUPS[3]:
    key(n, "transform/opacity", 11.6, 100)
    key(n, "transform/opacity", 12.05, 0)

# ---------- beat 4: book + calm character ----------
for n in GROUPS[4]: trim(n, 11.6, 16)
fade("bg_twilight", 11.6, 12.2); place("bg_twilight", 11.6)
pop("book", 12.05, dur=0.6)
key("book", "transform/rotationY", 12.05, -26)   # 3D tilt settling flat
key("book", "transform/rotationY", 12.9, 0)
key("book", "transform/position", 13.5, pos("book", dy=-8))
key("book", "transform/position", 15.2, pos("book", dy=6))
slide_in("char_calm", 12.35, dy=90, dur=0.6)
for i in range(3):
    pop(f"check{i+1}", 13.0 + i * 0.35, dur=0.4)
slide_in("t4_line1", 12.6, dy=40)
pop("t4_line2", 13.25, dur=0.65)
pop("ribbon_next", 14.3)

# ---------- effects ----------
for bg in ("bg_dark", "bg_cream", "bg_twilight"):
    C("effect.apply", effect="Gaussian Blur", layers=[bg])
    key(bg, "effects/#1/blurriness", 0, 7)
for n in ("card1","card2","card3","card4","card5","card6","res1","res2","res3","book"):
    C("effect.apply", effect="Drop Shadow", layers=[n])
    key(n, "effects/#1/distance", 0, 14)
    key(n, "effects/#1/softness", 0, 22)
    key(n, "effects/#1/opacity", 0, 90)
for n in ("t1_line3", "t2_line2", "t4_line2"):
    C("effect.apply", effect="Glow", layers=[n])
    key(n, "effects/#1/threshold", 0, 55)
    key(n, "effects/#1/radius", 0, 14)
    key(n, "effects/#1/intensity", 0, 0.7)

# ---------- camera: 2.5D dolly / pan ----------
C("layer.newCamera", name="Cam", preset="35mm", dof=True, blurLevel=32,
  position=[600, 368, -1480], poi=[640, 360, 0])
cam_keys = [  # (t, position, poi)
    (0.0,  [600, 368, -1480], [640, 360, 0]),
    (2.1,  [632, 362, -1320], [650, 358, 0]),
    (4.2,  [668, 354, -1170], [665, 355, 0]),   # push in on clutter
    (5.8,  [652, 358, -1210], [655, 357, 0]),
    (7.4,  [640, 360, -1244], [640, 360, 0]),   # settle for phrase
    (8.0,  [600, 366, -1420], [630, 362, 0]),   # pull back into resources
    (11.6, [622, 362, -1340], [640, 360, 0]),
    (13.4, [648, 356, -1200], [652, 356, 0]),
    (16.0, [662, 352, -1140], [660, 354, 0]),   # final push
]
for t, p, poi in cam_keys:
    key("Cam", "transform/position", t, p)
    key("Cam", "transform/poi", t, poi)
key("Cam", "cameraOptions/focusDistance", 0, 1244)

json.dump(cmds, open(os.path.join(HERE, "scene1-commands.json"), "w"), ensure_ascii=False)
print("commands:", len(cmds))
r = subprocess.run([EC, "--empty", "run", "--commands",
                    os.path.join(HERE, "scene1-commands.json"),
                    "--save-as", os.path.join(HERE, "scene1-25d.ecproj"), "--json"],
                   capture_output=True, text=True)
print(r.stdout[-2000:]); print(r.stderr[-1000:], file=sys.stderr)
sys.exit(r.returncode)
