---
name: pillow-frame-qa
description: Use Python/Pillow as the automated QA lab of the book-summary pipeline — contact sheets, contrast, alpha, frozen-frame, banding, digit and Arabic-shaping checks on frames rendered by Remotion and EffectCraft. Use in every scene round, on every draft and before any final export.
---

# Pillow frame QA

The eye judges, Pillow measures. Every round of `docs/SCENE-WORKFLOW.md` runs these checks on the
real rendered frames (Remotion draft, EffectCraft draft, final master), not on source assets.
The pass/fail lists are in `docs/QUALITY-STANDARDS.md`; this skill is how to measure them.
QA scripts written for a scene live outside the repository with the other scene code; general check tools that
carry nothing from a scene live in `assets/` (`docs/STATUS.md`).

Status tags as in `skills/core/pillow-asset-factory/SKILL.md`.

## 1. Frames to check

Extract with ffmpeg at the times listed in the manifest (start, mid-motion, settle, before exit of
every beat; before and after every transition):

```bash
ffmpeg -v error -ss 4.50 -i draft.mp4 -frames:v 1 qa/f_004.50.png
```

For transparent planes from Remotion, add `-pix_fmt rgba` so alpha is kept. **verified**

## 2. Contact sheet

Tile the frames with Pillow, each with a label in Western digits (time and beat id), so the whole
scene reads at one glance in the round log. A grid of 4×N at 480 px wide per frame is readable
on a phone. **practice**

## 3. Arabic shaping parity (Remotion vs Pillow reference)

Render the same line, font file, weight and size in both tools on the same background, then:

1. Ink box of each: threshold the luminance difference from the background, `getbbox()`.
2. Align by searching offsets of ±3 px, and count pixels differing by more than 50%.

Pass: ink boxes equal within 2 px, and under 2% of ink pixels differ. **verified** on the
`docs/ARABIC-TYPOGRAPHY.md` §10 line: both 1830×95 px, 0.90% differing, mean difference 4/255.
A larger difference means a font fallback, a wrong weight axis, letter spacing, or a missing
`lang="ar"`: stop and fix before animating.

## 4. Contrast

Sample the text pixels (ink mask from §3) and the background directly behind them on the actual
frame, compute the WCAG ratio, and compare with `docs/DESIGN-SYSTEM.md` §1 (4.5:1 text, 3:1 large
titles and icons). Run it on frames after glow, depth of field and scrim, because EffectCraft
effects change the real contrast. **practice**

## 5. Alpha of planes

For each Remotion plane and Pillow plate:

- `im.getchannel("A").getextrema()` must be `(0, 255)` (real transparency and solid ink). **verified**
- Edge test: for white text, edge pixels with alpha 20–235 should stay near white in RGB. Dark
  edges mean the file was premultiplied or interpreted wrongly; fix before EffectCraft (set
  `interpretFootage` to `straight`, `skills/core/effectcraft-handoff/SKILL.md`). **practice**

## 6. Frozen frames and dead meters

- Whole frame: mean absolute difference between frames 0.5 s apart; a run under a small threshold
  for more than 4.5 s fails the rhythm rule. **practice**
- Element: crop the region of a meter or counter from the manifest and check it changes between
  its keyframes. This catches the scene-1 "frozen meter" defect. **practice**

## 7. Banding

On a frame from the compressed file, take a gradient row and count distinct steps per 100 px and
the longest flat run. Long flat runs with 1-level jumps = banding; rebuild the background with
dither and grain (`skills/core/pillow-asset-factory/SKILL.md` §3). **practice**

## 8. Digits and text source

Read every text string in the manifest and fail on Arabic-Indic digits (U+0660–U+0669,
U+06F0–U+06F9). Compare each string with the approved script line. **practice**

## 9. Delivery probe

```bash
ffprobe -v error -show_entries stream=codec_name,pix_fmt,color_range,color_space,color_primaries,color_transfer -of compact out.mp4
```

Delivery must read `yuv420p`, `tv`, `bt709` ×3. A Remotion render without
`--color-space=bt709 --pixel-format=yuv420p` came out `yuvj420p`, full range, `bt470bg`. **verified**

## 10. Write the result

Each check writes one line (pass/fail and the number) to `qa/report.txt`, and the failing ones go
into the round log of the scene brief (`docs/templates/scene-brief.md` §7).
