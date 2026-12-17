---
name: anicraft-part-animation
description: Animate the parts of a custom VectorCraft element inside the element (arms, head, a scale's beam) in AniCraft through its MCP server, and export a transparent PNG sequence for EffectCraft. Use after assets/vector_rig_check.py passes with --split, whenever a drawn element must move from inside, and when a motion is recorded in or rebuilt from the asset registry.
---

# AniCraft: in-element part animation (VectorCraft → AniCraft → EffectCraft)

AniCraft is the part-animation loop of the custom element path (Rafat's decision, 2026-12-17;
`docs/ASSET-LEVELS.md` §5 and §5.4). VectorCraft draws the element with `part-*` groups and
`pivot-*` joints, AniCraft moves the parts around their joints over MCP and exports a transparent
PNG sequence, and EffectCraft finishes the whole scene over MCP. Remotion (animated Arabic text,
counters) and Pillow (plates) work in parallel on the same scene (`docs/PIPELINE.md`).

**Status.** AniCraft is an **early alpha** ("not yet for production animation work", its README).
Every step below is tagged:

- **verified**: seen in Rafat's MCP test on the scene's hero element, 2026-12-17.
- **practice**: from AniCraft's own docs (README, `docs/mcp.md`, `docs/parity.md`,
  `docs/guide/reference/commands.md` on github.com/storytold/anicraft), not run in this project yet.

AniCraft is a clean-room rebuild of Adobe Animate in Rust: native `.anicraft` files (JSON), a desktop
app, a headless `anicraft-cli`, and an MCP server. Commands change between builds: before the first run
in a session, list them with the MCP tool `anicraft_commands` (filter `import`, `transform`, `export`,
`tween`) and use the ids and params it returns over the ones written here.

## 1. Safe intermediate: transparent PNG sequence only

- The only format that leaves AniCraft for the pipeline is a **PNG sequence with alpha**
  (`file.export_png_sequence` with `"background": false`; the default `true` paints the stage colour). **verified**
  (transparent PNG export in Rafat's test; the parameter name is **practice**).
- Not Lottie, GIF, WebM/MP4, SWF or SVG frames: none of them is tested in EffectCraft, and video loses alpha.
- 1920×1080 pipeline at **30 fps** (`docs/PIPELINE.md` §5). The stage is the element's own canvas, not the
  frame: its size and fps come from `anicraft/split.json` (§3).
- Alpha edges are checked before EffectCraft (`skills/core/pillow-frame-qa/SKILL.md`): RGBA, real 0–255
  alpha, no dark or light halo on anti-aliased edges. Whether AniCraft writes straight or premultiplied
  alpha is not documented: look at an edge pixel over black and over the cream surface before the first import.

## 2. The MCP server

```bash
anicraft-cli mcp --automation-read-root <check folder>/anicraft \
                 --automation-write-root <scene folder>/elements/<registry-id>
```

- Both roots are absolute paths that exist, and every file a command touches stays inside them. **practice**
- Tools: `anicraft_commands` (list), `anicraft_run` (one command), `anicraft_run_script` (several in order,
  stops at the first error and names the step), `anicraft_document` (stage, layers, keyframes, library,
  selection), `anicraft_render` (one frame as PNG, "exactly as exported"). **practice**
- Frames are **0-based in MCP params** and 1-based in the CLI's `--frame` flags. **practice**
- A command that would replace a file or lose unsaved work is refused until its params carry
  `"confirm": true`. **practice**
- Registering the server in the device or environment settings is Rafat's; the agent never edits settings.
- MCP is the route (`docs/ASSET-LEVELS.md` §5.0). The CLI (`anicraft-cli exec/run/render-seq`) is not used
  for production work.

## 3. Before import: the mandatory split

**Never import the full element SVG.** A full SVG import flattens the part groups and drops their
names, so nothing is left to rotate around a joint, and the pivot circles become visible shapes. **verified**
(Rafat's test, 2026-12-17).

```bash
python3 assets/vector_rig_check.py <name>.svg --id drawn.<name> --size <largest px> --min-size <px> \
    --angle 15 --out <check folder> --sheet --split
```

`--split` writes only when **every gate passes**, including the anatomical pivot gates
(`docs/ASSET-LEVELS.md` §5.3): no two pivots at one point, every pivot on its own part, every child's
joint on its parent. A rig whose pivots were never placed at real joints fails here, not in AniCraft.

It writes to `<check folder>/anicraft/`:

| File | What |
|---|---|
| `<part>.svg` | one per part: that part's own shapes only (children in their own files), no pivot circles, on the **full element canvas** (same viewBox), ancestors' transforms kept |
| `static.svg` | shapes outside every part, if any |
| `split.json` | `stage` (width, height at `--size`, fps 30, transparent), `layers_bottom_to_top` (part, file, layer and symbol name `part-<name>`, parent, `pivot_px`, `own_center_px`, `own_bbox_px`), `source_sha256` |

The pose sheet (`rig-sheet.png`) is looked at before AniCraft: every part turns from its joint.

## 4. Build the rig in AniCraft

All commands go through `anicraft_run_script`, one script per step, so a failure names its step.

1. **Document** at the stage size, transparent: `file.new {"width": W, "height": H, "fps": 30}`. **practice**
2. **One layer and one symbol per part**, bottom to top as in `split.json`:
   - `layer.new {"name": "part-<name>"}`
   - `file.import_to_library {"path": "<part>.svg", "name": "part-<name>"}` makes a graphic symbol
   - `library.place {"symbol": <id from library.items>, "x": ..., "y": ...}` centres the symbol on x, y.
   **practice.** Whether the symbol's bounds are the SVG canvas or the part's shapes is not documented: place
   at the stage centre first, `anicraft_render` frame 0, and compare with the clean SVG at the same size.
   If the part sits off, place at `own_center_px` instead. Write which one worked in §8 of this file.
   - Fallback if a library import misbehaves: `file.import {"path": ..., "layer": ...}`, select the layer's
     content, `modify.convert_to_symbol {"name": "part-<name>", "kind": "graphic"}`. **practice**
3. **Pivot**: `modify.transformation_point {"x": pivot_px.x, "y": pivot_px.y}` on each instance. **verified**
   (arms and head turned around their joints in Rafat's test; the command route is **practice**).
   Check it: rotate each part by ±15° (`element.set_transform {"rotation": 15}`), `anicraft_render`, compare
   with `rig-sheet.png`, then set the rotation back to 0.
4. **Parents** from `split.json`: `layer.set_parent {"parent": <parent layer id>, "layer": <child layer id>}`.
   **practice, untested**: the hero test had no chain (arm > forearm > hand). Until a chain is tested,
   animate a child's angle as its own key and check every frame of the render.
5. **Save** the project: `file.save {"path": "<scene folder>/elements/<registry-id>/<motion>.anicraft"}`
   (`"confirm": true` to replace). **practice**

## 5. Animate

- Rotation keys per part: `motion.set_key {"property": "rotation", "value": <deg>, "frame": <0-based>,
  "layer": <id>}`, or keyframes plus a classic tween (`timeline.insert_keyframe`, `timeline.create_tween
  {"easing": ...}`). AniCraft has 8 ease presets and custom curves; pick one with `ease.list`. **practice**
- Values: timing and easing from `docs/DESIGN-SYSTEM.md` §2; the allowed range per part from the identity
  card (`assets/identity/<id>.md` §2). Follow-through and overshoot on limbs are fine; not on text (there is
  none in a drawn element).
- A motion recorded in the registry (§7) is rebuilt from its `keys` exactly, frame for frame.
- Look before exporting: `anicraft_render` on the first, middle and last frame of each move.

## 6. Export and hand off

1. `file.export_png_sequence {"dir": "<scene folder>/planes/<registry-id>-<motion>/", "background": false}`;
   `scale` only if the stage was made smaller than the largest on-screen size (never upscale in EffectCraft
   above 100%, `docs/PIPELINE.md` §5). **verified** (transparent PNG), parameters **practice**.
2. Check with Pillow: frame count = motion frames, RGBA, alpha edges, first frame = the rest pose.
3. EffectCraft imports it like a Remotion plane: `file.import` with `"sequence": true, "frameRate": 30`, then
   alpha interpretation (`skills/core/effectcraft-handoff/SKILL.md` §2), over MCP.
4. Lines in the layer manifest: `tool: "anicraft"`, `source: planes/<registry-id>-<motion>/`.

## 7. Record a reusable motion

AniCraft has no motion presets yet (planned as P-041 in its parity table). Rafat's decision (2026-12-17):
an approved motion is a reusable vector asset like the element itself, so its `.anicraft` file goes to the
R2 vector library next to the element's version, `<chosen.master>motions/<motion>.anicraft`
(`docs/ASSET-LEVELS.md` §5.6 and §6.1). The registry entry holds the motion as data, field `motions`
(`assets/README.md`), with the file's key and sha256:

```json
"motions": [{"name": "wave-right", "tool": "anicraft", "anicraft_version": "<build used>", "fps": 30,
  "frames": 24, "loop": true, "ease": "<ease preset or curve name>",
  "keys": {"arm-right": [[0, 0], [12, -25], [24, 0]], "head": [[0, 0], [12, 6], [24, 0]]},
  "status": "tested", "tested": "2026-12-17",
  "file": "characters/people/drawn.hero/v1/motions/wave-right.anicraft", "sha256": "<sha256 of the uploaded file>"}]
```

- `keys`: per part, `[frame, degrees]` or `[frame, degrees, scale]`, frames 0-based, around the part's pivot.
- `status: tested` only after its PNG sequence sat in a real scene in EffectCraft; `untested` otherwise.
- Approved = `status: tested`. Only then: upload the `.anicraft` to `file` through the protected R2 link
  (`docs/ASSET-LEVELS.md` §6.5; the token arrives at run time and is never written anywhere), pull it back once
  and compare sha256, then write `file` and `sha256`. An untested motion has no `file`.
- An uploaded motion file is never overwritten: a changed motion gets a new name (`wave-right-2`) and entry.
- `asset_registry.py validate` checks names, parts against `chosen.parts`, 30 fps, rising frames, that a
  loop ends on the pose it starts on, and that a tested motion's `file` is exactly the R2 key with a sha256.
- Reuse: pull the version and the motion file, compare both sha256, split, open the `.anicraft`, export.
  If a newer AniCraft build cannot open it, rebuild from `keys` and save it under a new name.
- An identity element lists the same motions in its card (§4 of `docs/templates/identity-card.md`).
- While a motion is being made, its `.anicraft` and the PNG sequence stay in the scene folder outside the repo.
  The PNG sequence never goes to R2, and nothing of this goes into the repo.

## 8. Not tested yet: say so before relying on it

- Walk cycles and any motion where a part changes its parent or swaps drawings.
- Shape tweens (`timeline.create_shape_tween`), and shape hints.
- Complex elements: characters with many parts, chains of three or more, bones and IK (`bone.*`).
- `layer.set_parent` chains; symbol bounds on `library.place`; `modify.transformation_point` over MCP.
- Gradients, clip paths and masks inside a part after import.
- Straight vs premultiplied alpha in the PNG sequence, and the sequence inside EffectCraft over MCP.
- `macro.save` for repeating a build script.
- Whether a `.anicraft` file is self-contained or points to the split SVG files by local path, which decides
  what must sit beside it after it is pulled from R2. Check before the first upload that it holds no local path
  and no secret.

If AniCraft fails on an element, the two earlier paths stay documented: Remotion turns the parts of the
clean SVG (`docs/ASSET-LEVELS.md` §5.4, path A), or EffectCraft takes one PNG layer per part (path B).
