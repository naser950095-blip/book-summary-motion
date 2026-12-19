---
name: anicraft-part-animation
description: Animate the parts of a custom VectorCraft element inside the element (arms, head, a scale's beam, a character's idle, gesture or walk) in AniCraft through its MCP server, and export a transparent PNG sequence for EffectCraft. Use after tools/vector_rig_check.py passes with --split, whenever a drawn element must move from inside, when choosing between layer parenting and bones/IK, and when a motion is recorded in or rebuilt from the asset registry.
---

# AniCraft: in-element part animation (VectorCraft → AniCraft → EffectCraft)

AniCraft is the part-animation loop of the custom element path (Rafat's decision, 2026-12-17;
`stages/06-assets/ASSET-LEVELS.md` §5 and §5.4). VectorCraft draws the element with `part-*` groups and
`pivot-*` joints, AniCraft moves the parts around their joints over MCP and exports a transparent
PNG sequence, and EffectCraft finishes the whole scene over MCP. Remotion (animated Arabic text,
counters) and Pillow (plates) work in parallel on the same scene (`rules/PIPELINE.md`).

**Status.** AniCraft is an **early alpha** ("not yet for production animation work", its README).
Every step and rule below carries one tag, and the tag is the whole claim:

- **verified**: seen in Rafat's MCP test on the scene's hero element, 2026-12-17.
- **documented**: written in a source (linked in §13), not run in this project yet. For AniCraft this means
  its docs on `main` as read on 2026-12-18 (version 0.3.0), which may not match the build Rafat runs.
- **inferred**: our application of a documented principle to this pipeline (a number, a check, a split
  between tools). Not tested anywhere; calibrate it in the first scene and write the result in §12.

A rule that is documented or inferred is a plan, not a proven step: say so before a scene depends on it.

**Layers** (`rules/RULE-LAYERS.md`; a second axis, separate from the status tags above):

- `[binding]`: measurable correctness that breaks the motion silently: P2, P6, P9, P10, E1, E2, E5, the walker's root
  without easing in E7, E9, E10, R3–R6, F1 and F2. A failure is a known defect.
- `[guideline]`: the rig choice and the values: P1, P3–P5, P7, P8, E3, E4, E6, E8, E11–E15 and their numbers in
  `rules/DESIGN-SYSTEM.md` §2.1. Depart with a reason in the motion record or the scene brief §5.2.
- `[creative]`: the performance: which gesture, which pose, its timing and attitude. For a key or identity element,
  show **two different performances** of the key moment on `keys.png` before finishing, and recommend one
  (`rules/RULE-LAYERS.md` §3). The rules make a motion correct; they do not make it interesting.

AniCraft is a clean-room rebuild of Adobe Animate in Rust: native `.anicraft` files (JSON), a desktop
app, a headless `anicraft-cli`, and an MCP server. Commands change between builds: before the first run
in a session, list them with the MCP tool `anicraft_commands` (filter `import`, `transform`, `export`,
`tween`, `bone`, `parent`) and use the ids and params it returns over the ones written here.

Rule ids: P plan, E execute, R review, F fix. They are the rounds of `rules/ROUNDS.md` for this task
(at least two full rounds, no delivery while a fixable defect is known, the delivery names the weakest moving
part and what was done to it), and map
one to one to the research report of 2026-12-18 (Arabic ids ت، ن، ر، ص in the same order).

## 1. Safe intermediate: transparent PNG sequence only

- The only format that leaves AniCraft for the pipeline is a **PNG sequence with alpha**
  (`file.export_png_sequence` with `"background": false`; the default `true` paints the stage colour). **verified**
  (transparent PNG export in Rafat's test; the parameter name is **documented**).
- Not Lottie, GIF, WebM/MP4, SWF or SVG frames: none of them is tested in EffectCraft, and video loses alpha.
- 1920×1080 pipeline at **30 fps** (`rules/PIPELINE.md` §5). The stage is the element's own canvas, not the
  frame: its size and fps come from `anicraft/split.json` (§3). "Frame" below means a frame at 30 fps.
- Alpha edges are checked before EffectCraft (`skills/core/pillow-frame-qa/SKILL.md`): RGBA, real 0–255
  alpha, no dark or light halo on anti-aliased edges. Whether AniCraft writes straight or premultiplied
  alpha is not documented: look at an edge pixel over black and over the cream surface before the first import.

## 2. The MCP server

```bash
anicraft-cli mcp --automation-read-root <check folder>/anicraft \
                 --automation-write-root <scene folder>/elements/<registry-id>
```

- Both roots are absolute paths that exist, and every file a command touches stays inside them. **documented**
- `<scene folder>` is `~/bsm/books/<video-id>/scenes/scene_XX/` in the executor's environment, checked at the start of the conversation
  (`WORKFLOW.md` §2.1). The write root never points outside the book folder, so the server itself refuses a stray write.
  An approved library element is read from `~/bsm/library/`, never copied into the book folder.
- Tools: `anicraft_commands` (list), `anicraft_run` (one command), `anicraft_run_script` (several in order,
  stops at the first error and names the step), `anicraft_document` (stage, layers, keyframes, library,
  selection), `anicraft_render` (one frame as PNG, "exactly as exported"). **documented**
- Frames are **0-based in MCP params** and 1-based in the CLI's `--frame` flags. **documented**
- A command that would replace a file or lose unsaved work is refused until its params carry
  `"confirm": true`. **documented**
- Registering the server in the device or environment settings is Rafat's; the agent never edits settings.
- MCP is the route (`stages/06-assets/ASSET-LEVELS.md` §5.0). The CLI (`anicraft-cli exec/run/render-seq`) is not used
  for production work, except `anicraft-cli --version` to write the build into the motion record.

**First runs, in this order** (each one tests what the next depends on; write each result in §12):

1. `anicraft-cli --version`, then `anicraft_commands` filtered by `bone` and `parent`: do the commands in §5–§7 exist
   in this build, with these params?
2. `file.new_sample {"which": "arm"}`: AniCraft's own three-layer parented arm. Test a parenting chain over MCP on it
   (§5 step 4, E1) before any element of ours.
3. Idle on the scene's hero element (§7.2), then a gesture (§7.3), then a walk (§7.4) last.

## 3. Before import: the mandatory split

**Never import the full element SVG.** A full SVG import flattens the part groups and drops their
names, so nothing is left to rotate around a joint, and the pivot circles become visible shapes. **verified**
(Rafat's test, 2026-12-17).

```bash
python3 tools/vector_rig_check.py <name>.svg --id drawn.<name> --size <largest px> --min-size <px> \
    --angle 15 --out <check folder> --sheet --split [--walk]
```

`--split` writes only when **every gate passes**, including the anatomical pivot gates
(`stages/06-assets/ASSET-LEVELS.md` §5.3): no two pivots at one point, every pivot on its own part, every child's
joint on its parent. A rig whose pivots were never placed at real joints fails here, not in AniCraft.
`--walk` adds the walking-character warning of P3. The coarse joint-overlap warning of P5 runs always.

It writes to `<check folder>/anicraft/`:

| File | What |
|---|---|
| `<part>.svg` | one per part: that part's own shapes only (children in their own files), no pivot circles, on the **full element canvas** (same viewBox), ancestors' transforms kept |
| `static.svg` | shapes outside every part, if any |
| `split.json` | `stage` (width, height at `--size`, fps 30, transparent), `layers_bottom_to_top` (part, file, layer and symbol name `part-<name>`, parent, `pivot_px`, `own_center_px`, `own_bbox_px`), `source_sha256` |

The pose sheet (`rig-sheet.png`) is looked at before AniCraft: every part turns from its joint.

## 4. Plan round: choose the rig

| Rule | Do | Check | Source |
|---|---|---|---|
| **P1** Rig type per motion | Idle and gestures on chains of up to 3 parts: **layer parenting**. A walk, a planted foot, a hand that reaches a point, hair or a tail that bounces: **armature** (bones). | The motion record has `rig: parenting` or `rig: armature` (§11). | Both tools **documented** ([commands], [bones], [ADR0113]); the split between them **inferred** |
| **P2** One object per part layer | A parented layer follows the **bottom-most object** on its parent layer, so a part layer holds one symbol instance and nothing else. | `anicraft_document`: every `part-*` layer has one element. | **documented** [ADR0113] |
| **P3** The hip is a walker's root | hip → torso → neck → head; hip → thigh → shin → foot (→ toes); torso → upper arm → forearm → hand. | `split.json`: the root part of a walking character is the hip or pelvis. `vector_rig_check.py --walk` warns otherwise. | **documented** [Godot]; Waist and Hip tags in [CA-walk] |
| **P4** The rest pose is drawn for the motion | For a walk: side view, limbs straight and vertical, joints drawn at angle 0. | The identity card names the view; frame 0 = the clean SVG. | **documented** [CA-walk] |
| **P5** Overlapping round joints | Each part reaches under its neighbour with a round overlap around the pivot, so turning shows no gap. | Pose sheet at ±15° shows no gap; `vector_rig_check.py` warns (coarse, from boxes) when a joint is not inside both parts; then R5. | **inferred**: [ToonBoom] says articulations are needed, not their shape |
| **P6** Limits before keys | Every knee and elbow gets min and max angles before its first key, so no joint bends backwards. | `bone.info` shows limits on every knee and elbow; the numbers are in the identity card §2. | **documented** `bone.set_limits` [commands]; bend direction in Limb IK [CA-body] |
| **P7** Motion spec before keys | kind (`idle`, `gesture`, `walk`), length, loop, and the key poses with their frames. | The fields sit in the registry record (or the scene's notes for a one-off) before the build. | **inferred** |
| **P8** Walk timing | Two steps per second = 15 frames per step at 30 fps; a full cycle = two steps = 30 frames. Normal walk: 12–16 frames per step, fewer is faster (`rules/DESIGN-SYSTEM.md` §2.1). | `frames_per_step` in the record is 12–16, or `pace_note` says why not (`validate`). | Two steps per second **documented** [CA-body]; the range **inferred**. [Adobe-walk]'s "8 frames" names no frame rate, so it is not used |
| **P9** Travel from stride | `travel_px_per_frame = stride_px / frames_per_step`. For a walk in place, EffectCraft moves the plane at exactly this speed, linearly. | The slope of the plane's position keys in EffectCraft = record value × plane scale; `validate` checks the formula. | Body Speed 100% "to avoid the feet appearing to slide" **documented** [CA-body]; formula and use **inferred** |
| **P10** One controller per part | A part driven by IK gets no hand rotation key; a part on an armature gets no motion tween. | No `rotation` keys on armature parts outside `bone.pose`. | **documented**: Walk and Limb IK on one puppet "may cause problems" [CA-body]; motion tweens refused on armature layers [ADR0043] |

**Documented limits that shape the choice** (AniCraft docs, 2026-12-18; check in `anicraft_commands`):

- An armature layer cannot follow a parent, but it can lead: the armature is the root and props follow it ([commands], `layer.set_parent`).
- Motion tweens are refused on armature layers: poses tween with classic tweens only ([ADR0043]).
- A parent that changes over time, rig mapping (moving a saved armature to another drawing), and squash and
  stretch on a bone are missing or partial ([parity]).
- No motion presets (P-041 in [parity]): this is why a reusable motion is data in the registry (§11).

## 5. Build the rig in AniCraft

All commands go through `anicraft_run_script`, one script per step, so a failure names its step. The model writes every
command and value in that script itself, after looking at the last `anicraft_render`; no program generates keyframes,
poses or paths (Rafat's binding rule, 2026-12-19, `WORKFLOW.md` §3.1, limit 5). If the server cannot be reached over MCP,
stop: no other local way (limit 6).

1. **Document** at the stage size, transparent: `file.new {"width": W, "height": H, "fps": 30}`. **documented**
2. **One layer and one symbol per part**, bottom to top as in `split.json` (P2):
   - `layer.new {"name": "part-<name>"}`
   - `file.import_to_library {"path": "<part>.svg", "name": "part-<name>"}` makes a graphic symbol
   - `library.place {"symbol": <id from library.items>, "x": ..., "y": ...}` centres the symbol on x, y.
   **documented.** Whether the symbol's bounds are the SVG canvas or the part's shapes is not documented: place
   at the stage centre first, `anicraft_render` frame 0, and compare with the clean SVG at the same size.
   If the part sits off, place at `own_center_px` instead. Write which one worked in §12.
   - Fallback if a library import misbehaves: `file.import {"path": ..., "layer": ...}`, select the layer's
     content, `modify.convert_to_symbol {"name": "part-<name>", "kind": "graphic"}`. **documented**
3. **Pivot**: `modify.transformation_point {"x": pivot_px.x, "y": pivot_px.y}` on each instance. **verified**
   (arms and head turned around their joints in Rafat's test; the command route is **documented**).
   Check it: rotate each part by ±15° (`element.set_transform {"rotation": 15}`), `anicraft_render`, compare
   with `rig-sheet.png`, then set the rotation back to 0.
4. **Rig**, by P1:
   - **Parenting**: `layer.set_parent {"parent": <parent layer id>, "layer": <child layer id>}` from `split.json`,
     **at frame 0, before any key (E1)**. With `keep: true` (the default) the child stays where it is at the
     playhead through one fixed correction, so parenting after keys pins the part to a random pose. The child
     follows position, rotation, scale and skew (not colour or alpha), its keys are in the parent's space, and a
     chain can be 64 layers long. Check: `layer.parents {"frame": 0}` matches `split.json`, and `anicraft_render`
     frame 0 = the clean SVG. **documented** [ADR0113]; **untested here**: the hero test had no chain.
   - **Armature**: `bone.add` links the symbol instances into an armature; dragging from the tip turns the joints
     above it (CCD solver). `bone.set_limits` on every knee and elbow (P6), `bone.pin` to keep a bone still while
     the bones under it are dragged ("to keep the shoulder in place while you move the hand"), `bone.pose` to
     lock a pose on a key, `bone.solve` to reach a target, `bone.info` to read joints and limits. **documented**
     [bones], [commands]; **untested**: whether `bone.*` works over MCP on symbols imported from split files (the
     guide assumes symbol instances, which is what `file.import_to_library` makes).
5. **Save** the project: `file.save {"path": "<scene folder>/elements/<registry-id>/<motion>.anicraft"}`
   (`"confirm": true` to replace). **documented**

## 6. Execute round: rules for every motion

| Rule | Do | Check | Source |
|---|---|---|---|
| **E1** Parent at frame 0 | See §5 step 4. | `layer.parents {"frame": 0}` = `split.json`; frame 0 = clean SVG. | **documented** [ADR0113] |
| **E2** Rotation only below the root | Position and scale on the root only; rotation on the rest. Exception: breathing (E8). | No `x`, `y` or `scale` keys on a non-root part except breathing. | **documented** [Godot] ("to avoid unwanted position and scale paths") |
| **E7** Easing | Limb swings and gestures ease in and out; a walker's root travel has **no ease**, or its speed changes and the foot slides. Pick easings with `ease.list` (Classic, nine families from Quad to Elastic with in, out and in-out, and custom curves; [tweens]), not from a count. | Root position step between frames is constant ±0.5 px in a walk. | Slow in and out **documented** [12P]; eased pose tweens **documented** [ADR0043]; the root rule **inferred** |
| **E10** Expressions and hand poses swap, never warp | One graphic symbol per face or hand, one named frame per expression; switch with `element.set_loop {"loop": "single_frame", "first_frame": <n>}` as a key. | Never two expressions visible at once; frame names in the identity card. | Command **documented** [commands]; swap sets **documented** [CA-swap]. **Not supported by our split yet**: it needs expression frames drawn in VectorCraft and a split that exports one symbol with several frames (`project/STATUS.md`) |
| **E12** Overlap | A child lags its parent by 2–4 frames, or soft parts (hair, scarf, a book page) get a spring on their bone. Springs stay off while posing and go on before export. | The forearm's rotation peak comes 2–4 frames after the upper arm's. | Drag and overlap **documented** [12P]; `bone.set_spring`, `bone.enable_springs` **documented** [ADR0084]; the frames **inferred**, matching the 2–4 frame tracking lag in `rules/DESIGN-SYSTEM.md` §2 |
| **E13** No twins | Arms or legs never move identically at the same time: 1–2 frames apart or a different range. | No two mirrored parts share a curve frame for frame. | Principle **documented** [12P] ("twins" look lifeless); the offset **inferred** |
| **E14** Soft parts with Asset Warp | `warp.pin_add`, `warp.pin_move` with as few pins as possible; never on a symbol (shapes and bitmaps only). Pin the rigid parts. | Pin count per shape in the record's notes. | "Use as few pins as possible" **documented** [AE-puppet]; the symbol limit **documented** [tweens] |
| **E15** Squash and stretch for props only | Keep area (constant volume) on a falling book or a ball, not on a character's rigid limbs. | No Keep-area tween on a character part. | Tool **documented** [tweens]; props only **inferred** |

Springs are computed, not stored: preview = export, and a bounce fades out within 6 seconds ([ADR0084]).

## 7. Execute round: by kind of motion

### 7.1 Values

Numbers for breathing, head tilt, blinks, anticipation, settle and overlap are **proposed and inferred**, and live
in `rules/DESIGN-SYSTEM.md` §2.1 (the only source of values, `AGENTS.md` §5). Calibrate them in the first scene.
The allowed range per part comes from the identity card (`assets/identity/<id>.md` §2). Follow-through and
overshoot on limbs are fine; not on text (there is none in a drawn element).

### 7.2 Idle: the moving hold

A visible character never freezes (the moving hold, "so a still character does not look lifeless", [12P]).

- **E8** Three motion layers on different cycles: breathing (torso `scale_y` around the chest pivot, like
  Breathe in [CA-auto] and a Bend pin on a chest in [AE-puppet]), a small head tilt on a cycle that does not divide
  the breathing cycle (so the pattern does not repeat mechanically), and blinks at irregular intervals (Auto Blink
  with Randomness in [CA-auto]). Check: R4. Principles **documented**; numbers **inferred** (§7.1).
- **E9** The loop closes on every layer: the loop length is a common multiple of the breathing and tilt cycles,
  or the blink hides the seam. Check: last frame = frame 0 (`validate` checks the keys), then R6. **inferred**

### 7.3 Gesture

- **E11** Anticipation, action, overshoot, settle: a small move the other way first, the action, an overshoot (Back
  easing or an extra key), then a settle. Check: the main part's angle curve has a reverse value before the move
  and an overshoot after it. Anticipation and follow-through **documented** [12P]; frame counts **inferred** (§7.1).

### 7.4 Walk (armature)

- **E3** Four poses per step: contact (both feet on the ground, widest stride), down (hip lowest), passing, up (hip
  highest). At about 15 frames per step: frames 0, 4, 7, 11. Check: the hip height curve has two lows and two
  highs per cycle. Poses **documented** [Adobe-walk], [Jarabo]; frames **inferred**.
- **E4** The arm swings against the leg on the same side. Check: at contact, the upper arm's angle has the opposite
  sign of the thigh's on the same side. **documented** [Jarabo]
- **E5** Lock the stance foot: during stance the foot stays put on screen. The `bone.solve` target is fixed at the
  contact point on every key and the thigh and pelvis follow. Check: R3. `bone.solve` and `bone.pin` **documented**
  [commands]; their Adobe twins Pin Feet When Standing and Ground Detection **documented** [CA-body]; the procedure
  **inferred**.
- **E6** Toes bend on push-off: a separate toes part with its pivot at the ball of the foot bends while the heel
  lifts, about Toe Bend 50% ([CA-body], default 50%). Check: the back foot before passing shows the heel up and the
  toes down. Toe Bend **documented**; a separate part **inferred**, because a part's pivot in AniCraft does not
  change over time.
- Root travel and plane speed: P9 and E7. A walk is always `loop: true`, `frames = 2 × frames_per_step`, and its
  record holds `stride_px`, `frames_per_step`, `travel_px_per_frame` and the foot `contacts` (§11).

Before relying on a walk, read the Adobe walk setup ([CA-walk]): side view, straight vertical limbs, each limb its
own group, the leg pinned to the body with a Hinge attach style ([CA-attach]).

## 8. Review round: measurable checks

`tools/motion_check.py` runs R2–R6 on the exported PNG sequence (Pillow), with joint and foot positions from a
tracks file the agent writes from `bone.info` (armature joints) or the `space` matrices of `layer.parents` ×
`pivot_px` (parenting). It is a check tool, not scene code. The sequence and tracks stay outside the repo.

```bash
python3 tools/motion_check.py <scene>/planes/<id>-<motion>/ --out <check folder>/motion \
    [--loop] [--hold 40-55] [--tracks tracks.json] [--travel <px per frame>] [--keys 0,4,7,11]
```

| Check | What | Tag |
|---|---|---|
| **R1** Pose sheet ±15° | Already in §3, plus a render of each part at its two limits. | **verified** (sheet), limits **inferred** |
| **R2** Cycle sheet | Every frame of one cycle stacked at 30% opacity (an onion skin, `onion.png`) and the key poses side by side (`keys.png`). Look: hand and head arcs smooth, no jumps. | arcs **documented** [12P]; the sheet **inferred** |
| **R3** Foot slip | For each stance frame, the foot pivot's stage position (plus the plane's travel in EffectCraft) moves no more than 1 px at stage size. | data sources **documented**; the limit **inferred** |
| **R4** Freeze | No more than 8 identical frames in a row for a visible character, except a hold declared with `--hold` and written in the card. | **inferred** from the moving hold |
| **R5** Joint gap | In every frame, alpha at each joint's screen position ≥ 250. A gap means the turn uncovered what is under the joint. | **inferred** |
| **R6** Loop seam | The change from the last frame to frame 0 is close to the change from frame 0 to 1: no jump on repeat. | **inferred** |
| **R7** Walk numbers | Frames per step in range (P8), two lows and two highs of the hip (E3, from a `hip` track), arm against leg (E4), angles inside the limits (`bone.info`, P6). | per rule |
| **R8** Silhouette | The gesture's key frame rendered black on white: does the gesture read from the shape alone? | staging **documented** [12P]; the check **inferred** |
| **R9** Round question | The questions of `rules/ROUNDS.md`, with the weakest moving part named in the round log. The stop rule there (§3) decides when the rounds end. | project rule |

## 9. Fix round

- **F1** A foot slides: set root travel or plane speed to `stride_px / frames_per_step`, or re-key the IK target.
  Never nudge the plane in EffectCraft until it "looks right".
- **F2** A gap at a joint: fix the drawing in VectorCraft (a wider round overlap), export and split again. Never
  patch it in AniCraft, like the pivot rule in `stages/06-assets/ASSET-LEVELS.md` §5.4.1.
- **F3** A joint flips: set its limits, or redraw the rest pose with a slight bend in the right direction
  (**documented** as a principle in Limb IK, [CA-body]).
- **F4** Mechanical or frozen motion: delay the children, break the symmetry, add a moving-hold layer, then R4 again.
- **F5** A jump at the loop: match both ends and the easing at the seam.
- **F6** A spring shakes: raise its damping, or switch springs off before export. Springs are stateless, so the
  preview matches the export.
- **F7** AniCraft fails on the element: the two fallback paths stay as they are (Remotion, or EffectCraft with a
  layer per part, `stages/06-assets/ASSET-LEVELS.md` §5.4.3), and what failed is written in the scene brief.

## 10. Export and hand off

1. `file.export_png_sequence {"dir": "<scene folder>/planes/<registry-id>-<motion>/", "background": false}`;
   `scale` only if the stage was made smaller than the largest on-screen size (never upscale in EffectCraft
   above 100%, `rules/PIPELINE.md` §5). **verified** (transparent PNG), parameters **documented**.
2. Check with Pillow: frame count = motion frames, RGBA, alpha edges, first frame = the rest pose; then §8.
3. EffectCraft imports it like a Remotion plane: `file.import` with `"sequence": true, "frameRate": 30`, then
   alpha interpretation (`skills/core/effectcraft-handoff/SKILL.md` §2), over MCP. For a walk in place, the
   plane's position keys are linear at `travel_px_per_frame` × plane scale (P9).
4. Lines in the layer manifest: `tool: "anicraft"`, `source: planes/<registry-id>-<motion>/`.

## 11. Record a reusable motion

AniCraft has no motion presets yet (planned as P-041 in its parity table). Rafat's decision (2026-12-17):
an approved motion is a reusable vector asset like the element itself, so its `.anicraft` file goes to the
Drive asset library (`stages/06-assets/ASSET-LEVELS.md` §6) next to the element's version, `<chosen.master>motions/<motion>.anicraft`
(`stages/06-assets/ASSET-LEVELS.md` §5.6 and §6.1). The registry entry holds the motion as data, field `motions`
(`assets/README.md`), with the file's key and sha256:

```json
"motions": [{"name": "wave-right", "kind": "gesture", "rig": "parenting", "tool": "anicraft",
  "anicraft_version": "<build used>", "fps": 30, "frames": 24, "loop": true, "ease": "<ease preset or curve name>",
  "keys": {"arm-right": [[0, 0], [12, -25], [24, 0]], "head": [[0, 0], [12, 6], [24, 0]]},
  "status": "tested", "tested": "2026-12-17",
  "file": "characters/people/drawn.hero/v1/motions/wave-right.anicraft", "sha256": "<sha256 of the saved file>"},
 {"name": "walk-side", "kind": "walk", "rig": "armature", "tool": "anicraft", "anicraft_version": "<build used>",
  "fps": 30, "frames": 30, "loop": true, "ease": "classic in-out; root linear",
  "stride_px": 120, "frames_per_step": 15, "travel_px_per_frame": 8,
  "contacts": {"foot-left": [[0, 9]], "foot-right": [[15, 24]]},
  "keys": {"thigh-left": [[0, 20], [15, -20], [30, 20]], "thigh-right": [[0, -20], [15, 20], [30, -20]]},
  "status": "untested"}]
```

- `kind`: `idle`, `gesture` or `walk` (P7). `rig`: `parenting` or `armature` (P1).
- A walk also holds `stride_px`, `frames_per_step` (12–16, or a `pace_note` saying why not, P8),
  `travel_px_per_frame` (= stride ÷ frames per step, P9) and `contacts` (`{foot part: [[first, last], ...]}`,
  the stance frames R3 checks). A walk loops, and `frames = 2 × frames_per_step`.
- `keys`: per part, `[frame, degrees]` or `[frame, degrees, scale]`, frames 0-based, around the part's pivot.
  For an armature, the bone angle of the part at each locked pose.
- `status: tested` only after its PNG sequence sat in a real scene in EffectCraft; `untested` otherwise.
- Approved = `status: tested`. Only then: save the `.anicraft` to `file` in the Drive asset library (`stages/06-assets/ASSET-LEVELS.md` §6.5)
  (`stages/06-assets/ASSET-LEVELS.md` §6.5; the token arrives at run time and is never written anywhere), pull it back once
  and compare sha256, then write `file` and `sha256`. An untested motion has no `file`.
- A saved motion file is never overwritten: a changed motion gets a new name (`wave-right-2`) and entry.
- `asset_registry.py validate` checks names, kind and rig, parts against `chosen.parts`, 30 fps, rising frames,
  that a loop ends on the pose it starts on, the walk fields and their formula, and that a tested motion's `file`
  is exactly the library key with a sha256.
- Reuse: pull the version and the motion file, compare both sha256, split, open the `.anicraft`, export.
  If a newer AniCraft build cannot open it, rebuild from `keys` and save it under a new name.
- An identity element lists the same motions in its card (§4 of `stages/06-assets/identity-card.md`).
- While a motion is being made, its `.anicraft` and the PNG sequence stay in the scene folder outside the repo.
  The PNG sequence never goes to the library, and nothing of this goes into the repo.

## 12. Not tested yet: say so before relying on it

Documented in AniCraft 0.3.0 but **never run in this project**:

- Bones and IK (`bone.add`, `bone.pose`, `bone.solve`), joint limits (`bone.set_limits`), bone pinning (`bone.pin`),
  springs (`bone.set_spring`), shape bones (`bone.add_in_shape`, `bone.paint_weights`), and whether `bone.*` works over
  MCP on symbols imported from split files.
- `layer.set_parent` chains with `keep: true` and `layer.parents` space matrices; `file.new_sample {"which": "arm"}`.
- Motion tweens and the Motion Editor (`motion.set_key`), Keep area, Asset Warp, `element.set_loop` swaps,
  `timeline.reverse_frames`, `timeline.convert_to_frame_by_frame`.

Not tested in any form:

- Walk cycles, idles and gestures on a real character; every inferred number in `rules/DESIGN-SYSTEM.md` §2.1.
- `tools/motion_check.py` on a real AniCraft sequence (tried on made-up frames only), and a tracks file built from
  real `bone.info` or `layer.parents` output.
- Swapping drawings (E10) and any motion where a part changes its parent.
- Shape tweens (`timeline.create_shape_tween`), and shape hints.
- Symbol bounds on `library.place`; `modify.transformation_point` over MCP.
- Gradients, clip paths and masks inside a part after import.
- Straight vs premultiplied alpha in the PNG sequence, and the sequence inside EffectCraft over MCP.
- `macro.save` for repeating a build script.
- Whether a `.anicraft` file is self-contained or points to the split SVG files by local path, which decides
  what must sit beside it after it is copied from the library. Check before the first save that it holds no local path
  and no secret.
- The AniCraft build Rafat runs is not recorded yet: the first motion record writes it.

If AniCraft fails on an element, the two earlier paths stay documented: Remotion turns the parts of the
clean SVG (`stages/06-assets/ASSET-LEVELS.md` §5.4, path A), or EffectCraft takes one PNG layer per part (path B).

## 13. Sources

Read as text on 2026-12-18; nothing here was run. Community search found no published AniCraft walk or gesture
examples; the one community AniCraft skill (skills.sh, midasmatterhorn/artcraft-skills) covers the tool surface only.

- [bones] AniCraft guide, masks, guides, camera and bones: https://github.com/storytold/anicraft/blob/main/docs/guide/masks-guides-camera-bones.md
- [tweens] AniCraft guide, tweens: https://github.com/storytold/anicraft/blob/main/docs/guide/tweens.md
- [commands] AniCraft command reference: https://github.com/storytold/anicraft/blob/main/docs/guide/reference/commands.md
- [parity] AniCraft parity with Animate: https://github.com/storytold/anicraft/blob/main/docs/parity.md
- [ADR0043] bones and inverse kinematics: https://github.com/storytold/anicraft/blob/main/docs/adr/0043-bones-and-inverse-kinematics.md
- [ADR0084] bone springs: https://github.com/storytold/anicraft/blob/main/docs/adr/0084-bone-springs-joint-translation-and-editing-members.md
- [ADR0113] layer parenting: https://github.com/storytold/anicraft/blob/main/docs/adr/0113-layer-parenting.md
- [CA-walk] Character Animator, create walk cycles: https://www.adobe.com/learn/adobe-character-animator/web/create-walk-cycles
- [CA-body] Character Animator, Body: directly controlled (Walk, Limb IK): https://helpx.adobe.com/adobe-character-animator/using/behaviors/body-directly-controlled.html
- [CA-auto] Character Animator, Body: auto-animating (Breathe, Auto Blink): https://helpx.adobe.com/adobe-character-animator/desktop/behaviors/learn-more-about-behaviors/body--auto-animating-.html
- [CA-attach] Character Animator, mesh, attachments and handles: https://helpx.adobe.com/adobe-character-animator/desktop/rigging/attachment-and-handles.html
- [CA-swap] Character Animator, triggering and controlling puppets (swap sets): https://helpx.adobe.com/adobe-character-animator/desktop/creating-and-controlling-puppets/triggering-and-controlling-puppets.html
- [AE-puppet] After Effects, animating with Puppet tools: https://helpx.adobe.com/en/after-effects/using/animating-puppet-tools.html
- [12P] Twelve basic principles of animation (Thomas and Johnston, 1981): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
- [Adobe-walk] Adobe, animation walk cycle: https://www.adobe.com/uk/creativecloud/animation/discover/animation-walk-cycle.html
- [Jarabo] walking: https://soma.sbcc.edu/users/ajarabo/Animation/walking.htm
- [Godot] cutout animation: https://github.com/godotengine/godot-docs/blob/stable/tutorials/animation/cutout_animation.rst
- [ToonBoom] about articulations: https://docs.toonboom.com/help/harmony-24/advanced/rigging/about-articulation.html
