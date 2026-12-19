---
name: effectcraft-handoff
description: Bring Pillow plates and Remotion transparent planes into an EffectCraft 0.26 composition as 3D layers, keep frames, alpha and depth in sync with the layer manifest, and send finished scenes back out for assembly. Use whenever a book-summary scene moves between Pillow, Remotion and EffectCraft, in either direction.
---

# EffectCraft hand-off (Pillow + Remotion → EffectCraft → assembly)

The three tools work together, each at full strength (`rules/PIPELINE.md`). Pillow makes the
static plates, Remotion makes the timed planes (animated Arabic text, counters, charts),
EffectCraft places both in 2.5D space and adds camera, light, depth of field, motion blur and
finishing. This skill is the joint between them. Camera, depth and effect values:
`rules/DESIGN-SYSTEM.md` §3 and `skills/core/book-summary-25d-playbook/SKILL.md`. Commands:
`skills/tools/effectcraft-motion/references/command-catalog.md`.

**Status: needs a real trial.** EffectCraft was not run in the 2026-12-16 trial. The commands below
are from the EffectCraft command catalog above and EffectCraft's footage documentation; the inputs (Remotion
PNG sequences and ProRes 4444 with alpha) were verified on the Remotion side only. Mark each step
verified in this file once it runs on 0.26.0.

## 1. Inputs

| From | What | Format |
|---|---|---|
| Pillow | backgrounds, cards, icons, cut-outs, Arabic baked into images | PNG, RGBA, straight alpha, trimmed (`skills/core/pillow-asset-factory/SKILL.md`) |
| Remotion | animated Arabic text, meters, counters, charts, template blocks | PNG sequence `planes/<id>/element-0000.png …` (first choice) or ProRes 4444 `.mov` (`skills/core/remotion-arabic-motion/SKILL.md` §6) |
| AniCraft (custom element, first choice) | a part-animated element, finished as one plane | transparent PNG sequence `planes/<registry-id>-<motion>/element-0000.png …`, imported like a Remotion sequence (`skills/core/anicraft-part-animation/SKILL.md` §6) |
| VectorCraft (custom element, fallback) | parts of a rigged element, or one Remotion plane of it | `parts/<name>.png` on one shared canvas + `rig.json` from `tools/vector_rig_check.py` (`stages/06-assets/ASSET-LEVELS.md` §5.4.3) |
| Manifest | centre, scale, z, in/out, `tool`, `source` per layer | `manifest.json` (`stages/07-layers-text/layer-manifest.example.json`) |

## 2. Import

Commands are written as `command {arguments}`, as in the catalog, and sent through the EffectCraft MCP server
(`command_run`, or `command_batch` for a few layers), written by the model itself: no script generates them
(`WORKFLOW.md` §3.1, limits 5 and 6).

Pillow plate:

```
file.import {"paths": ["plates/card_night.png"]}
```

Remotion plane as an image sequence (pass the first frame):

```
file.import {"paths": ["planes/line_01/element-0000.png"], "sequence": true, "frameRate": 30}
```

Then set the alpha interpretation explicitly, never `guess`:

```
file.interpretFootage {"items": ["<item id>"], "alpha": "straight", "frameRate": 30}
```

PNG from Pillow and Remotion is straight alpha. A dark halo around white Arabic text means the
interpretation is wrong. ProRes 4444 from Remotion: import is **not documented** for EffectCraft;
try one file, inspect the edges with `render-frame`, and record the right `alpha` value here.

## 3. Place as 3D layers

1. `layer.addItem {item, time: <in>}` with `time` = the layer's `in` from the manifest, so the
   plane's frame 0 lands on its first visible frame.
2. `layer.setSwitch {layers, switch: "threeD", value: true}`, and the same for `motionBlur`.
3. Position and scale with the perspective compensation of `rules/DESIGN-SYSTEM.md` §3
   (`(Z + z) / Z`), z from the manifest.
4. Name the layer exactly as the manifest `id` (checked by `rules/QUALITY-STANDARDS.md` §3).
5. A Remotion plane must not need scale above 100% for text; if it does, re-render it larger in
   Remotion instead of scaling up here.

Build a whole scene this way through MCP: the model writes the import commands itself, copying each layer's values
from the manifest, a few layers per `command_batch` call, and looks at a `render_frame` after each call. No script
generates the commands or a batch file from the manifest, and the CLI's `run --commands` is not used (Rafat's rule,
2026-12-19: the model works inside the tool, call by call; `WORKFLOW.md` §3.1, limit 5). The call log is a proof file.

### 3.1 A rigged custom element (parts that move inside it)

The first choice for a custom element whose parts move is AniCraft (`skills/core/anicraft-part-animation/SKILL.md`):
the element then arrives as an ordinary transparent PNG sequence and needs nothing below. This section is
the fallback, path B in `stages/06-assets/ASSET-LEVELS.md` §5.4.3: use it only when AniCraft cannot do the motion, or
when a part must move in depth with the 3D camera (its own z, light or shadow per part).

Send these commands through the EffectCraft MCP server (`command_run`, or `command_batch` for the
whole rig). The CLI is only for long renders on Colab (`stages/06-assets/ASSET-LEVELS.md` §5.0).

1. Import every `parts/<name>.png` as above (straight alpha). They share one canvas, so no offsets.
2. Per part: `layer.setTransform {layers, prop: "anchor", value: pivot_px}`, with `pivot_px` from `rig.json`.
3. Position: the root part at element place + `pivot_px`; each child at its own `pivot_px`.
4. `layer.setParent {layers: [child], parent: <parent layer>, compensate: false}` for every part, as
   `parent` in `rig.json` says, then animate `rotation`/`scale` on the parts. Stack by `order` (higher on top).
5. Name the layers `<element id>/<part>` so the frame check can find them.

**Not run yet**: whether `compensate: false` with these positions keeps every part in place at rest
on 0.26.0, and whether importing the element's SVG or PDF-compatible `.ai` directly as a composition
keeps its groups as layers (that would replace the part PNGs). Mark here once tried.

## 4. What EffectCraft adds on top

Camera moves and depth of field, lights and shadows, motion blur, glow on the key word only,
adjustment layers, grain, expressions for secondary motion, and transitions inside 3D space.
Recipes: `skills/core/book-summary-25d-playbook/SKILL.md` and `rules/VISUAL-EDITING.md`. Do not re-animate in
EffectCraft what Remotion already animated (text reveals, counters): move the plane, not its
contents.

Rules that cross tools:

- Depth of field must not soften a line that is being read; keep the text plane at the focus
  distance while its reading time runs (`rules/QUALITY-STANDARDS.md` §4).
- The camera is still or near-still during a line's reading time (`rules/VISUAL-EDITING.md`).
- Glow and DoF change real contrast: run `skills/core/pillow-frame-qa/SKILL.md` §4 on the
  EffectCraft draft, not only on the Remotion plane.
- Glow, blur and DoF on text stay inside the caps of `rules/DESIGN-SYSTEM.md` §4 (copied in
  `skills/core/book-summary-25d-playbook/SKILL.md`), and every effect on text passes
  `tools/text_clarity_check.py` on a real frame (`skills/core/pillow-frame-qa/SKILL.md` §4.1).

## 5. Templates for repeated scenes

A scene template that repeats (`rules/SCENE-TEMPLATES.md`: comparison, steps, causal chain, flipped card...) can be an Essential Graphics template:
`essential.exportTemplate` once, then `effectcraft-cli render --template T.ectemplate --values V.json`
per instance, with values generated from the manifest. Text inside such a template stays a Remotion
plane or a Pillow plate until Arabic shaping inside EffectCraft passes (`rules/ARABIC-TYPOGRAPHY.md` §10).

## 6. Output and assembly

- Master per scene: ProRes 422 HQ, picture only (`--audio off`); availability in 0.26.0 is still
  to be checked (`rules/QUALITY-STANDARDS.md` §1).
- Planes going back to Remotion (for example a 3D shot used inside a 2D template): ProRes 4444 or a
  PNG sequence with alpha (`channels: "rgba"`).
- Assembly of scenes with music and effects: Remotion `<Series>` + `<Audio>`, or ffmpeg
  (`WORKFLOW.md` §3 stages 09–10, `stages/09-sound/SOUND.md`).

## 7. Trial checklist (run once, then mark verified above)

- [ ] Remotion PNG sequence imports at 30 fps, frame 0 lands on the manifest `in`.
- [ ] `alpha: straight` gives clean edges on white and yellow Arabic text over `hub_dark` and `daylight_cream`.
- [ ] ProRes 4444 from Remotion imports, and which `alpha` value is right.
- [ ] A 10 s scene with a camera push keeps text sharp at 100% scale.
- [ ] Render time of a mixed scene at 720p draft and 1080p final.
- [ ] A rigged element (§3.1): parts stay in place at rest after `setParent`, and a child follows its parent's rotation.
- [ ] A VectorCraft SVG or `.ai` imported directly as a composition: are its `part-*` groups separate layers?
- [ ] An AniCraft PNG sequence (`background: false`) imports with clean edges: straight or premultiplied alpha.
