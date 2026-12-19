---
name: book-summary-25d-playbook
description: Build Arabic book-summary explainer scenes (Antidote flat-vector style) as layered 2.5D EffectCraft compositions from Pillow plates and Remotion planes — camera, depth, transitions, effects, and render strategy including Colab GPU. Use for every scene of the book-summary series, together with the Pillow and Remotion skills, after the Antidote style skill.
---

# Book-summary 2.5D playbook (EffectCraft part of the three-tool pipeline)

Written from the verified scene-1 build of «فن اللامبالاة» (2026-12-16,
EffectCraft 0.26.0, 38 layers, 1280×720 test). Read together with
`skills/core/antidote-explainer-video/SKILL.md` (style) and `skills/tools/effectcraft-motion/SKILL.md`
(tool operation). Every number here (colours, scrim, easing, depth, camera, effect values) is
also kept in `rules/DESIGN-SYSTEM.md`, which wins if the two ever differ. Arabic text rules:
`rules/ARABIC-TYPOGRAPHY.md`. Scene shapes and the layer manifest: `rules/SCENE-TEMPLATES.md`.
Checks before any render: `rules/QUALITY-STANDARDS.md`. How every montage task is worked (at least two
rounds of plan, execute, self-review on real frames, fix, improve; no delivery with a known defect;
the delivery names the weakest element): `rules/ROUNDS.md`.

Layers (`rules/RULE-LAYERS.md`): **Depth rules** and **Text clarity limits** are `[binding]`; transitions,
effect values and style anchors are `[guideline]` (pick what serves the scene, depart with a written reason in the
scene brief §5.2); the shot idea itself is `[creative]`, proposed at the storyboard.

Status of each claim: **verified** means it was run on 0.26.0 in the scene-1 build;
**to verify** means it is planned or computed and has not been run yet.

## Pipeline

Pillow, Remotion and EffectCraft work together on every scene, each at full strength; the split
and the hand-off contracts are in `rules/PIPELINE.md`. This playbook covers the EffectCraft part:
2.5D assembly, camera, depth, light and finishing.

1. **Inputs**: Pillow plates and the layer manifest (`skills/core/pillow-asset-factory/SKILL.md`)
   and Remotion transparent PNG-sequence planes for every animated Arabic line, meter, counter and
   chart (`skills/core/remotion-arabic-motion/SKILL.md`); who makes what is in `rules/PIPELINE.md` §3.
   Native EffectCraft text layers are still **not** used for Arabic: RTL shaping inside EffectCraft
   is unverified.
2. **Assemble in EffectCraft** through its MCP server, commands written by the model call by call, never generated and
   never `run --commands` (`WORKFLOW.md` §3.1, limits 5 and 6; the CLI line below is history). Formerly: `effectcraft-cli run --commands file.json`
   (hundreds of commands in one session; each CLI call is its own session,
   always finish with `--save-as`). Plates and planes come in as 3D layers
   (`skills/core/effectcraft-handoff/SKILL.md`, **to verify** for Remotion sequences).
   Comp: 1920×1080 final / 1280×720 test,
   30fps, classic3D, motion blur on (comp + every layer). **Verified** at 720p.
   This batch syntax is the one proven on 0.26.0; `skills/tools/effectcraft-motion/SKILL.md`
   documents an older `run <id> <json>` form from 0.18.
3. **QA with snapshots** (`render-frame` at each beat + transitions, measured with
   `skills/core/pillow-frame-qa/SKILL.md`) before any full render, in every round of `rules/ROUNDS.md`.
   Never render blind.
4. **Render**: drafts locally (`--quality draft`, ~2.7fps at 720p CPU, **verified**).
   Finals at 1920×1080 on Colab GPU (`effectcraft-cli --gpu render ...`):
   **to verify** — no Colab render has run yet, so the flag position, GPU
   support in that build and the speed are unconfirmed. Until it runs, plan a
   local 1080p render as the fallback. Render the picture with `--audio off`;
   music and sound effects, when used, are mixed outside and muxed at
   delivery (`stages/09-sound/SOUND.md`).
   Master: ProRes 422 HQ (listed on 0.18; confirm with `renderQueue.formats`
   on 0.26.0); delivery H.264 encoded from the master (command in
   `rules/QUALITY-STANDARDS.md`).

## Depth rules (learned the hard way) [binding]

- Classic-3D sorting **hides foreground layers placed at z > 0** behind the
  character/background planes. Keep every foreground layer at **z ≤ 0**:
  character 0, cards −15…−65, text −80…−105, dim scrim −110,
  key phrase −145…−155. Backgrounds alone sit at z +320.
- Compensate perspective so elements keep their designed size/position at
  rest: with camera zoom Z (1244.44 for 35mm at 720p, **verified**; 1866.67 at
  1080p, **to verify**), scale factor `(Z + z) / Z` and position pulled from
  centre by the same factor.
- Moving from the 720p test to the 1080p final: multiply every z above by 1.5
  so z/Z stays constant and the parallax looks the same (table in
  `rules/DESIGN-SYSTEM.md` §3, **to verify** on the first 1080p render).
- Camera at z = −Z makes the z=0 plane render 1:1. Animate dolly/pan in
  small moves (push in on clutter, settle for the key phrase, pull back
  for resource cards, final push on the book). Enable DOF with a low
  blur level (~32) and focus distance = Z.

## Transitions between beats [guideline]

- Every transition has a story reason and comes from the approved list in `rules/VISUAL-EDITING.md` §2.1 (which wins),
  or is a new type approved at the chapter's animatic; the book's style card may prefer some types.
  A crossfade between groups is the **Dissolve** type and is used only for memory and callbacks
  (10–15 frames), never as the default way between beats.
- Backgrounds of later beats sit behind earlier ones in the 3D sort, so a new background
  placed later will not cover the old beat by itself (**verified** in the scene-1 build).
  Clear the outgoing beat this way instead:
  - **Cut, shape match cut, colour match cut, through-object**: trim the out point of every
    layer of the outgoing beat to the cut frame, and the in point of the incoming beat to the
    same frame. The full-frame object (match by colour, through-object) covers the cut.
  - **Mask wipe from the right**: the wipe edge reveals the incoming beat; the outgoing layers
    end at the frame the wipe completes.
  - **Dissolve** (memory only): hold-key opacity at the start, fade the outgoing group to 0 over
    10–15 frames while the incoming group fades in.
  Trimming in/out points to each beat also saves render time.
- Dim-behind key phrase: full-frame solid scrim `#0A0514` (opacity 0→78 over
  dark surfaces, 0→88 over cream; scene 1 used 88) in front of the beat,
  phrase layers in front of the scrim.

## Effects that earn their cost [guideline]

Values below were set at 720p. Pixel-based values (shadow distance and softness,
glow radius, blur) may need ×1.5 at 1080p: compare one frame at both sizes before
locking them.

- Drop Shadow on cards and book cover with the shadow tokens in `rules/DESIGN-SYSTEM.md` §5
  (`shadow-near` at rest: distance 21, softness 33 at 1080p, which is the scene-1 value 14 / 22
  at 720p × 1.5), cast down-right from the one key light at the top left. Check the direction
  on a real frame (**to verify** in EffectCraft).
- Gentle Glow on the single keyword per beat (threshold ~55,
  radius ~14, intensity ~0.7 — stronger turns Arabic glyphs into blobs).
  These are also the **ceiling** on any text (next section).
- Gaussian Blur ~7 on backgrounds for depth separation (never on a text layer).

## Text clarity limits (hard caps, every scene and every template) [binding]

Copied from `rules/DESIGN-SYSTEM.md` §4, which wins if the two ever differ. Sharp, readable Arabic
comes before any effect. Added after a test run (2026-12-18) in which the closing text was glowed
until its letters blurred. The caps are **inferred** from the scene-1 values and a synthetic test,
and are calibrated on the next scene.

- Glow only on the single keyword of the moment. Never on a whole line, a paragraph, the closing
  title, or the book title and author.
- Glow caps on text: intensity ≤ 0.7, radius ≤ 14 px at 720p (≤ 21 px at 1080p), threshold ≥ 55.
  One Glow per text layer; no Glow adjustment layer above text. The ×1.5 move to 1080p keeps the
  look, it never raises the glow.
- No Gaussian Blur on text. Depth of field keeps a text layer in focus for its whole reading time.
  Motion blur on text only while it enters or exits.
- Reading time is never shortened: `rules/ARABIC-TYPOGRAPHY.md` §8 is a minimum, counted from the
  moment the line is fully visible, and no transition, effect or music cue cuts into it.
- The logo-sting recipe in `skills/tools/effectcraft-motion/references/recipes.md` (intensity 1.2,
  radius 20) is for logos and images only, never for text, the closing included.
- **Any effect that touches text is checked on a real frame before delivery**: `render_frame` with
  the effects on, and again with the text effects off, then
  `python3 tools/text_clarity_check.py --ref <off>.png --frame <on>.png --box <text box>`
  (`skills/core/pillow-frame-qa/SKILL.md` §4.1). The measured limit wins over the parameter caps:
  if the caps pass and the check fails, lower intensity, then radius, and write it in the round log.
  An effect that breaks a cap is a known defect: no delivery with it (`rules/ROUNDS.md`).
- Book cover entrance: pop scale + rotationY from −26° settling to 0.

## Known losses to fix in finals

- Animated counters/meters exported as static layers freeze (the energy
  meter sat at 82 then jumped to 16). Fix: build the meter in Remotion
  (value interpolated per frame, Western digits, colour from the value) and
  import it as a plane; it drained smoothly from 82 to 16 in the 2026-12-16
  Remotion trial (**verified** on the Remotion side, import **to verify**).
  Inside EffectCraft alone, keyframe a mask/clip so the level drains gradually.
- Character micro-motion (bobbing, floating cards) must be re-keyframed
  per layer; add gentle float keys (amplitude in `rules/DESIGN-SYSTEM.md` §2)
  to the character and props so nothing sits dead still. **Never float text
  layers or the key phrase**: settled text stays still until it exits.

## Style anchors (Antidote) [guideline]

Colour tokens: `rules/DESIGN-SYSTEM.md` §1 (hub `#0F071C`, cream `#F2DEC8`,
yellow `#F6C927`, ink `#1C1421`, and the accents). Tilted yellow ribbon tags,
white polaroid cards, RTL layout with the protagonist on the right, cards
revealed right-to-left, a visual beat every 2.5–4.5s without cutting any text
short of its reading time, icons and images per `stages/06-assets/VISUAL-ASSETS.md`,
no voiceover for now (music and effects allowed per
`stages/09-sound/SOUND.md`) — on-screen text carries the meaning. Length 8–18 minutes.
