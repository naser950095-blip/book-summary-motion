---
name: pillow-asset-factory
description: Build the static assets of a book-summary scene in Python/Pillow at full strength — banding-free backgrounds, cards and shadows, tinted icons, cleaned cut-outs, Arabic text baked into images, and the layer manifest — ready to hand to Remotion and EffectCraft. Use whenever a scene needs a plate, texture, icon, photo or drawing prepared, before any Remotion or EffectCraft work on that element.
---

# Pillow asset factory

Pillow is one of the three tools of the pipeline, used together with Remotion and EffectCraft,
each at full strength (`rules/PIPELINE.md`). Pillow owns every **static pixel**: what is drawn once
and then moved, lit or revealed by the other two. It also owns automated QA
(`skills/core/pillow-frame-qa/SKILL.md`).

Checked on Pillow 13.0.0 with libraqm 0.11.0 (2026-12-16). Status tags: **verified** = run in the
sandbox trial; **practice** = documented upstream behaviour or common practice, not run here.

Work method: every element and every plate is built in rounds (plan, execute, self-review on the real
export at its size in the frame, fix, improve), at least two, with no delivery while a fixable defect is
known, and the delivery names the weakest element and what was done to it (`rules/ROUNDS.md`).

Values (colours, scrim, depth) come from `rules/DESIGN-SYSTEM.md`. Text rules from
`rules/ARABIC-TYPOGRAPHY.md`. Asset sources from `stages/06-assets/VISUAL-ASSETS.md`. Scene code and the build
script stay outside this repository; the snippets below are generic patterns, not scenes.

## 1. Environment check (every run)

```python
from PIL import features, __version__
assert features.check("raqm"), "libraqm missing: Arabic will break"
print(__version__, features.version("raqm"))
```

Write both versions into the manifest `build` field. **verified**

## 2. Output contract

- `PNG`, mode `RGBA`, **straight** (non-premultiplied) alpha, sRGB. **practice**
- One element per file, named by its manifest `id`. Trimmed to its ink box plus padding,
  never a full 1920×1080 canvas with one small object in it (keeps EffectCraft and Remotion fast).
- If the element will be shown above 100% scale in EffectCraft (far z, camera push-in),
  render it larger by the same factor (`rules/PIPELINE.md` §5).
- Deterministic: seed every random source (`numpy.random.default_rng(seed)`), so a rebuild gives
  identical pixels and QA diffs stay meaningful.

## 3. Backgrounds without banding

Dark full-frame gradients band after H.264. Build in float, dither, add grain, quantise last:

```python
import numpy as np
from PIL import Image
rng = np.random.default_rng(7)
h, w = 1080, 1920
t = np.linspace(0, 1, h)[:, None, None]             # vertical 0..1
top, bot = np.array([15, 7, 28.]), np.array([35, 23, 51.])
img = top + (bot - top) * t                          # float32 gradient
img = np.broadcast_to(img, (h, w, 3)).copy()
img += rng.uniform(-0.5, 0.5, img.shape)             # dither (breaks the 8-bit steps)
img += rng.normal(0, 1.6, (h, w, 1))                 # mono film grain, sigma 1.2-2.0
Image.fromarray(np.clip(img, 0, 255).round().astype("uint8")).save("bg.png")
```

**verified** (sandbox frames showed no visible steps). Judge banding only on a frame taken from the
compressed delivery file, never on the PNG (`rules/QUALITY-STANDARDS.md` §4).
Pillow 13: saving mode `I` to PNG no longer clips; convert to `I;16` explicitly if you keep a
16-bit master of a gradient. **practice**

## 4. Shapes, cards and soft shadows

`ImageDraw` shapes have no anti-aliasing. Draw at 4× and downscale with `LANCZOS`. **practice**

Shadows: draw the shape's alpha, blur it, offset, tint, then composite under the card.
**Blur in premultiplied mode**, or the soft edge turns dark:

```python
from PIL import ImageFilter
soft = layer.convert("RGBa").filter(ImageFilter.GaussianBlur(r)).convert("RGBA")
```

**verified**: blurring a red-on-transparent RGBA directly gave edge pixels `(28,0,0,28)`;
through `RGBa` they stay `(255,0,0,28)`. `resize()` on RGBA already handles alpha correctly in
Pillow 13 (verified), so the rule is for filters.

Shadow that must follow a moving light belongs in EffectCraft (Drop Shadow on the 3D layer),
not baked here. Bake only shadows that never move relative to their object, and bake them with
the tokens and the single light direction in `rules/DESIGN-SYSTEM.md` §5: offset down-right
(x = y = +0.707 × distance), blur = softness, colour `shadow_dark` or `shadow_warm` at the token's
opacity. Never bake a shadow under a layer that also gets Drop Shadow in EffectCraft.

## 5. Icons (the four libraries first)

0. Choose the icon first: look it up in `assets/registry.jsonl`, otherwise compare candidates from all
   four libraries on a `tools/icons/find_icons.js` preview sheet and record the choice (`stages/06-assets/ASSET-SELECTION.md`).
1. Render the SVG with `tools/icons/build_icons.js` (Lucide, Tabler, Phosphor, Heroicons, with no preference among
   them; rules in `stages/06-assets/VISUAL-ASSETS.md`). It builds every icon in the registry, at its recorded stroke.
2. Re-tint in Pillow from the alpha, so every icon in a scene uses exact design-system colours:

```python
alpha = icon.getchannel("A")
tinted = Image.new("RGBA", icon.size, "#F6C927"); tinted.putalpha(alpha)
```

3. Check the 3:1 contrast table in `rules/DESIGN-SYSTEM.md` §1 before placing it.
4. Mirror directional icons for RTL (`ImageOps.mirror`); never mirror clocks, ✓ or digits.

Only when no library icon fits the topic: a real photo, drawing or generated image with a
transparent background and no watermark or logo (`stages/06-assets/VISUAL-ASSETS.md`). Compare those candidates
with `tools/image_candidates.py` (resolution against size × scale, true cut-out, edge halo).
A drawing whose parts must move inside it (an identity or key element) is not made here: it is drawn in
VectorCraft and checked with `tools/vector_rig_check.py` (`stages/06-assets/ASSET-LEVELS.md` §5). Ambient texture
(grain, scribbles, grids) is made here procedurally, with no library search (`stages/06-assets/ASSET-LEVELS.md` §2).

## 6. Cut-outs: photos and drawings

- Trim: `bbox = im.getchannel("A").getbbox()`; crop, then pad by 8–16 px. **verified**
- Defringe: a halo of the old background around a cut-out shows under EffectCraft lights.
  Erode the alpha by 1 px (`ImageFilter.MinFilter(3)` on the alpha channel) and re-feather
  by 0.5–1 px in `RGBa` mode. **practice**
- Reject any file whose alpha has no fully transparent pixel at its border (it is not a cut-out).
- Record source, licence and author in the manifest (`stages/06-assets/VISUAL-ASSETS.md`), with its `registry_id`.

## 7. Arabic text in Pillow

Animated Arabic text is set in Remotion (`skills/core/remotion-arabic-motion/SKILL.md`).
Pillow sets Arabic that is part of an image (a book cover, a sign inside a drawing) and the
**reference raster** used to check Remotion's shaping. Rules:

- `ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)`; draw with
  `direction="rtl", language="ar"` and an anchor (`"rs"` right-baseline for RTL lines). **verified**
- Whole line at once; never letter by letter; letter spacing 0 (`rules/ARABIC-TYPOGRAPHY.md`).
- Fonts: only the two locked files in `rules/ARABIC-TYPOGRAPHY.md` §2 (Cairo and Readex Pro, by
  SHA-256), at the size tokens in §3. Check the hash before a run.
- Variable fonts: read the axis order before setting it. For Cairo it is **Weight, Slant**
  (Readex Pro: **Weight, HEXP**, HEXP kept at 0):

```python
print([a["name"] for a in font.get_variation_axes()])   # [b'Weight', b'Slant']
font.set_variation_by_axes([700, 0])
```

  **verified** (passing `[0, 700]` silently set the wrong axis).
- Canvas margin ≥ 25% of the font size above and below the ink (`rules/ARABIC-TYPOGRAPHY.md` §4;
  the trial used 35%), so marks and descenders are never cut. Measure with `draw.textbbox(..., anchor=..., direction="rtl", language="ar")`. **verified**
- Western digits only (0–9). Mixed runs inside RTL follow the bidi algorithm: logical
  `3 values` displays as `values 3`. Wrap a run that must read as one unit in U+2066 … U+2069
  (LRI … PDI). **verified** (same result in Pillow and Chromium).

## 8. The layer manifest

Pillow writes `manifest.json` (format: `stages/07-layers-text/layer-manifest.example.json`). For each
layer it fills `tool`, `source`, size, centre, z, in/out, and for text the exact string, font file
and size. Remotion reads the same file for its props, EffectCraft is built from it. One manifest,
three readers: never let a value live in only one tool.

## 9. Hand-off checklist

- [ ] raqm present, versions written to the manifest.
- [ ] Every PNG is RGBA straight alpha, trimmed, named by `id`, listed in the manifest.
- [ ] Assets that will be scaled above 100% were rendered larger.
- [ ] Icons re-tinted to design-system colours and contrast-checked.
- [ ] No watermark, logo or AI-generated audio anywhere in the scene folder.
- [ ] At least two rounds on the real export; weakest element named in the round log (`rules/ROUNDS.md`).
