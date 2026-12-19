---
name: remotion-arabic-motion
description: Build the code-timeline part of an Arabic book-summary scene in Remotion at full strength — native Arabic RTL typography, mask and word reveals, live counters and meters with Western digits, data-driven templates from the layer manifest, transparent depth planes for EffectCraft, fast drafts and long-form assembly. Use for every animated Arabic text, number, chart or repeated template, and whenever a plane must be handed to EffectCraft.
---

# Remotion for Arabic motion

Remotion is one of the three tools of the pipeline, used together with Pillow and EffectCraft,
each at full strength (`rules/PIPELINE.md`). Remotion owns **everything that is timed code**:
animated Arabic typography, numbers, charts, data-driven templates, flat transitions, drafts,
transparent planes for EffectCraft, and the long-form assembly with music and effects.

Checked on Remotion 4.0.550 with Chromium 158, 1920×1080, 30 fps (sandbox, 2026-12-16).
Status tags: **verified** = run in that trial; **practice** = from Remotion's docs or common
practice, not run here. For general Remotion API rules read the upstream router
`skills/tools/remotion-best-practices/SKILL.md` (its linked sub-files are not in this repo;
install the full set with `npx skills add remotion-dev/skills` in your own environment).

Values come from `rules/DESIGN-SYSTEM.md`; text rules from `rules/ARABIC-TYPOGRAPHY.md`.
Work method: every text line, counter and plane is built in rounds (plan, execute, self-review on real
`npx remotion still` frames at the scene size, fix, improve), at least two, with no delivery while a fixable
defect is known, and the delivery names the weakest element and what was done to it (`rules/ROUNDS.md`).
Reading time (`rules/ARABIC-TYPOGRAPHY.md` §8) is a minimum and is never shortened.
The Remotion project and scene code stay **outside this repository**; snippets here are generic.

## 1. Arabic typography that shapes correctly

Chromium shapes Arabic with HarfBuzz. On the `rules/ARABIC-TYPOGRAPHY.md` §10 test line it matched
Pillow + raqm pixel for pixel (ink box 1830×95 in both, 0.90% pixels differing). **verified**
Conditions that made it match:

```tsx
import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';
loadFont({family: 'Cairo', url: staticFile('Cairo-VF.ttf'), weight: '200 1000'});

const arabic: React.CSSProperties = {
  fontFamily: 'Cairo', fontWeight: 700, fontSize: 64,
  direction: 'rtl', letterSpacing: 0, lineHeight: 1.38, whiteSpace: 'nowrap',
};
<div lang="ar" style={arabic}>{line}</div>
```

- Fonts are locked: Cairo (display) and Readex Pro (UI), the files and SHA-256 in
  `rules/ARABIC-TYPOGRAPHY.md` §2, sizes and line heights from the tokens in §3 (no free sizes).
  Load Readex Pro the same way (`weight: '160 700'`, axis `HEXP` left at 0); its shaping parity
  is still **to verify** before first use.
- The keyword style (heavier weight plus accent colour) is defined once in
  `rules/ARABIC-TYPOGRAPHY.md` §7. Reserve the heavy word's width in the line from the first
  frame (`display: inline-block` with `minWidth` measured at the heavy weight, text aligned right),
  so the weight swap does not push the other words (**to verify**).
- Shadows written in CSS (`box-shadow`, `filter: drop-shadow`) take the tokens and the
  down-right direction in `rules/DESIGN-SYSTEM.md` §5; no free values.
- Load the **same font file** Pillow uses, from `public/`, with `@remotion/fonts`. `loadFont`
  blocks rendering until the font is ready, so no frame renders with a fallback. **verified**
- `lang="ar"` and `direction: 'rtl'` on the paragraph; `letterSpacing: 0` always. **verified**
- `@remotion/google-fonts` also works per Remotion's docs but needs network at render time;
  prefer a local file so renders are reproducible. **practice**
- Before animating a new font, weight or line style, run the shaping parity check
  (`skills/core/pillow-frame-qa/SKILL.md` §3).
- Line fitting: `@remotion/layout-utils` `measureText`/`fitText` to choose a size that fits a box;
  never shrink below 40 px at 1080p. **practice**

## 2. Revealing Arabic without breaking it

Never split Arabic into letters: a letter alone loses its joined form. Two safe reveals:

**Mask reveal** (whole shaped line, a soft edge travels right → left):

```tsx
const p = interpolate(frame, [start, start + dur], [0, 1],
  {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.16, 1, 0.3, 1)});
const feather = 6, edge = (1 - p) * (100 + feather);
const mask = `linear-gradient(to left, black ${100 - edge}%, transparent ${100 - edge + feather}%)`;
<div style={{maskImage: mask, WebkitMaskImage: mask}}><div lang="ar" style={arabic}>{line}</div></div>
```

**verified** (mid-reveal frames show a clean soft edge, glyphs intact).

**Word reveal**: words as inline `<span>`s of **one** paragraph, each fading or rising in turn,
3–5 frames apart. The paragraph keeps its bidi order and shaping. **verified**

Timing: a line must stay fully visible for its reading time (`rules/ARABIC-TYPOGRAPHY.md`), counted
from the end of the reveal, and a settled line does not float (`rules/DESIGN-SYSTEM.md` §2).

## 3. Numbers, counters and meters

```tsx
const v = interpolate(frame, [a, b], [82, 16], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  easing: Easing.inOut(Easing.cubic)});
<span style={{fontVariantNumeric: 'tabular-nums', unicodeBidi: 'isolate', direction: 'ltr'}}>
  {Math.round(v)}%</span>
```

- Western digits only (0–9). `tabular-nums` stops the number from jittering as digits change. **verified**
- Isolate the number (`unicode-bidi: isolate`) so it cannot reorder the Arabic around it. **verified**
- Colour thresholds (green → `battery_critical` red) are computed from the value, so the meter
  never jumps. This removes the scene-1 "frozen meter" defect. **verified**

## 4. Data-driven templates from the manifest

- One composition per template in `rules/SCENE-TEMPLATES.md` (comparison, steps, phone screen, causal chain, quote poster...), fed by props.
- Read `manifest.json` in `calculateMetadata` to set `durationInFrames` and pass layer props, so
  times and strings live in one place (`rules/PIPELINE.md` §5). **practice**
- Seconds → frames with `Math.round(sec * fps)`; never hard-code frame numbers that the manifest
  already holds.
- Deterministic only: no `Math.random()` (use `random(seed)` from `remotion`), no time-of-day,
  no network during render. **practice**

### 4.1 A rigged custom element (parts that move inside it)

The first choice for moving parts inside a drawn element is AniCraft over MCP
(`skills/core/anicraft-part-animation/SKILL.md`). This section is the fallback, path A in
`stages/06-assets/ASSET-LEVELS.md` §5.4.3, for when AniCraft cannot do the motion or the element is a diagram
driven by data. A custom element from VectorCraft arrives as `<name>.clean.svg` + `rig.json` (`stages/06-assets/ASSET-LEVELS.md` §5).
Inline the SVG as JSX and, on each `<g id="part-...">`, set `transformBox: 'view-box'` and
`transformOrigin` to the part's `pivot` from `rig.json` (viewBox units), then animate `rotate`/`scale`
with the curves of §5. A part nested in another moves with it. Render it as a plane (§6) for EffectCraft.
**practice**: not yet rendered from a real VectorCraft export (`stages/06-assets/ASSET-LEVELS.md` §9).

## 5. Motion values

Use the curves of `rules/DESIGN-SYSTEM.md` §2 directly: `Easing.bezier(x1, y1, x2, y2)` takes the
same four numbers as CSS. Springs (`spring({frame, fps, config: {damping: 200}})`) give a settle
without overshoot; badge pops use the 0 → 112 → 100 scale keys from the same table. **verified**
for `Easing.bezier` and `spring`.

## 6. Planes for EffectCraft

Render each depth plane (text block, meter, chart) as its own composition with a transparent
background (no background element):

```bash
# first choice: PNG sequence (import is documented in EffectCraft)
npx remotion render src/index.ts TextPlane planes/text_01 --sequence --image-format=png
# alternative: one ProRes 4444 file with alpha (EffectCraft import not documented yet)
npx remotion render src/index.ts TextPlane planes/text_01.mov --codec=prores --prores-profile=4444 \
  --pixel-format=yuva444p10le --image-format=png
```

Both carried real alpha (0–255) in the trial; ProRes 4444 rendered 180 frames in 15.6 s and the
PNG sequence 60 frames in 5.9 s on 4 CPU cores. **verified** Plane size, start frame and alpha
interpretation follow the hand-off contract in `rules/PIPELINE.md` §5 and
`skills/core/effectcraft-handoff/SKILL.md`.

## 7. Drafts and delivery

- Fast 2D draft of the whole scene (Pillow plates as `<Img>`, text and meters live) to judge
  timing before EffectCraft: H.264 at 1080p rendered 180 frames in about 10 s. **verified**
- Any H.264 meant to be watched or delivered **must** use
  `--codec=h264 --crf=18 --color-space=bt709 --pixel-format=yuv420p`; without the flags the file
  came out full-range `yuvj420p` tagged `bt470bg`. **verified** Check with the ffprobe line in
  `skills/core/pillow-frame-qa/SKILL.md` §9.
- `@remotion/motion-blur` (`<CameraMotionBlur>`) can add blur to flat drafts; real camera blur is
  EffectCraft's. **practice**

## 8. Transitions and long-form assembly

- `@remotion/transitions` `<TransitionSeries>` for flat transitions between 2D sequences; the
  transition type and its reason follow `rules/VISUAL-EDITING.md`. **practice, not run**
- Assembly of finished scenes: `<Series>` of scene files with `<Audio>` for music and effects
  (`stages/09-sound/SOUND.md`: public-domain or free-licence audio, never generated). ProRes input and the
  −14 LUFS mix **need a real trial**; ffmpeg is the fallback.
- No voiceover now: do not add TTS, captions from speech, or the ElevenLabs/Whisper packages.

## 9. Rendering environment

- `npx remotion render` downloads its own headless Chrome. Where that download is blocked, pass
  `--browser-executable=<path>` to another Chromium (the trial used Chromium from the
  `@sparticuz/chromium` npm package). **verified**
- Licence: Remotion is free for individuals and companies up to 3 employees; larger companies need
  a Company License. Confirm before commercial use. **practice**
- Pin versions: all `remotion` and `@remotion/*` packages on the same exact version.

## 10. Hand-off checklist

- [ ] Same font file as Pillow, shaping parity passed for each new font, weight or size.
- [ ] No letter-split text; settled lines static; reading time respected.
- [ ] At least two rounds on real frames; weakest element named in the round log (`rules/ROUNDS.md`).
- [ ] Digits Western, `tabular-nums`, isolated.
- [ ] Planes transparent, sized for their EffectCraft scale, listed in the manifest with `tool: remotion`.
- [ ] Delivery flags present and ffprobe clean.
