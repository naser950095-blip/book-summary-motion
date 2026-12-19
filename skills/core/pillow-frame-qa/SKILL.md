---
name: pillow-frame-qa
description: Use Python/Pillow as the automated QA lab of the book-summary pipeline — contact sheets, contrast, alpha, frozen-frame, banding, digit and Arabic-shaping checks on frames rendered by Remotion and EffectCraft. Use in every scene round, on every draft and before any final export.
---

# Pillow frame QA

The eye judges, Pillow measures. These checks are necessary, never sufficient: passing every one of them (150 out of 150)
is not a finished round. Each round also needs the viewer review of `rules/ROUNDS.md` §1.1: look at the frames beside the
reference, write viewer notes, fix, look again (Rafat's binding rule, 2026-12-19). Every round of `rules/ROUNDS.md` runs these checks on the
real rendered frames (Remotion draft, EffectCraft draft, final master), not on source assets.
The pass/fail lists are in `rules/QUALITY-STANDARDS.md`; this skill is how to measure them.
QA scripts written for a scene live outside the repository with the other scene code; general check tools that
carry nothing from a scene live in `tools/` (`project/STATUS.md`).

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
`rules/ARABIC-TYPOGRAPHY.md` §10 line: both 1830×95 px, 0.90% differing, mean difference 4/255.
A larger difference means a font fallback, a wrong weight axis, letter spacing, or a missing
`lang="ar"`: stop and fix before animating.

## 4. Contrast

Sample the text pixels (ink mask from §3) and the background directly behind them on the actual
frame, compute the WCAG ratio, and compare with `rules/DESIGN-SYSTEM.md` §1 (4.5:1 text, 3:1 large
titles and icons). Run it on frames after glow, depth of field and scrim, because EffectCraft
effects change the real contrast. **practice**

### 4.1 Text clarity after effects

Contrast can pass while glow has already filled the gaps between letters. For every text line that has
an effect on it (glow, depth of field, blur, scrim, a camera move while it is read) and for the closing
title, render the same moment twice at the same size: once with every effect on, once with the text
effects switched off (or the Remotion plane at its rest position over the same background). Then:

```bash
python3 tools/text_clarity_check.py --ref off.png --frame on.png --box 600,420,1320,560 \
    --out /outside/the/repo/<scene>/clarity/<beat>
```

- **sharpness**: mean gradient on the letter edges, effects on ÷ effects off. Limit ≥ 0.75.
- **halo**: how far the gaps and counters moved toward the ink colour, as a share of the ink contrast. Limit ≤ 0.22.
- **growth**: how far the ink box spread. Limit ≤ 2 px.

It writes `report.json` and `compare.png` (off | on | difference ×4) for the round log; exit code 1 fails
the round. The caps on the effect settings are in `rules/DESIGN-SYSTEM.md` §4; when the caps pass and this
check fails, the check wins.

**inferred**, from a synthetic test (2026-12-18): white Arabic on `hub_dark` at 56 px and 30 px (720p), with a
stand-in glow made in Pillow (pixels above the threshold blurred and added back), not EffectCraft's own Glow:

| Stand-in glow (threshold, radius, intensity) | 56 px: sharpness, halo | 30 px: sharpness, halo | Result |
|---|---|---|---|
| 55, 10, 0.5 | 0.82, 0.14 | 0.87, 0.11 | pass |
| 55, 14, 0.7 (the cap) | 0.76, 0.21 | 0.84, 0.15 | pass, near the edge at 56 px |
| 60, 20, 1.2 (logo-sting recipe) | 0.63, 0.33 | 0.78, 0.23 | fail |
| 40, 30, 2.0 | 0.48, 0.49 | 0.70, 0.30 | fail |
| Gaussian blur 1.5 px on the text (soft DoF) | 0.47, 0.08 | 0.42, 0.08 | fail |

The growth measure moved by 1 px at most in that test, so it catches only a glow strong enough to thicken
the ink; sharpness and halo do the work. Calibrate all three on the first real EffectCraft frames and
write the result in `project/STATUS.md`.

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

Every check here runs in each round of `rules/ROUNDS.md` on real frames, and its numbers go into the
round log; a failing check is a known defect, and the task is not delivered with it.

Each check writes one line (pass/fail and the number) to `qa/report.txt`, and the failing ones go
into the round log of the scene brief (`stages/04-storyboard/scene-brief.md` §7).
