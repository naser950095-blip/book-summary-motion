---
name: book-summary-25d-playbook
description: Build Arabic book-summary explainer scenes (Antidote flat-vector style) as layered 2.5D EffectCraft compositions — layer export, camera, transitions, effects, and render strategy including Colab GPU. Use for every scene of the book-summary series after the Antidote style skill.
---

# Book-summary 2.5D playbook (EffectCraft finishing stage)

Written from the verified scene-1 build of «فن اللامبالاة» (2026-12-16,
EffectCraft 0.26.0, 38 layers, 1280×720 test). Read together with
`01-antidote-explainer-video.SKILL.md` (style) and `01-effectcraft-motion.SKILL.md`
(tool operation).

## Pipeline

1. **Build in code first.** The Python/Pillow pipeline owns layout, Arabic
   shaping (libraqm, RTL), Lucide icons, and timing. It is fast and stable.
2. **Export transparent layers**, one PNG per element (background, ribbon,
   each text line, each card, character, book cover, checks, meters),
   plus a manifest with centre position, base scale, rotation, depth.
   Arabic text stays as ready PNG layers — RTL shaping inside EffectCraft
   is unverified, do not use native text layers for Arabic yet.
3. **Assemble in EffectCraft** via `effectcraft-cli run --commands file.json`
   (hundreds of commands in one session; each CLI call is its own session,
   always finish with `--save-as`). Comp: 1920×1080 final / 1280×720 test,
   30fps, classic3D, motion blur on (comp + every layer).
4. **QA with snapshots** (`render-frame` at each beat + transitions)
   before any full render. Never render blind.
5. **Render**: drafts locally (`--quality draft`, ~2.7fps at 720p CPU);
   finals on Colab GPU (`effectcraft-cli --gpu render ...`) when units are
   available. No audio in this series (`--audio off`).

## Depth rules (learned the hard way)

- Classic-3D sorting **hides foreground layers placed at z > 0** behind the
  character/background planes. Keep every foreground layer at **z ≤ 0**:
  character 0, cards −15…−65, text −80…−105, dim scrim −110,
  key phrase −145…−155. Backgrounds alone sit at z +320.
- Compensate perspective so elements keep their designed size/position at
  rest: with camera zoom Z (1244.44 for 35mm at 720p), scale factor
  `(Z + z) / Z` and position pulled from centre by the same factor.
- Camera at z = −Z makes the z=0 plane render 1:1. Animate dolly/pan in
  small moves (push in on clutter, settle for the key phrase, pull back
  for resource cards, final push on the book). Enable DOF with a low
  blur level (~32) and focus distance = Z.

## Transitions between beats

- Backgrounds of later beats sit behind earlier ones in the 3D sort, so a
  plain slide/fade of the new background will not cover the old beat.
  **Crossfade whole groups**: hold-key opacity at the transition start,
  fade the outgoing group to 0 over ~0.5s while the incoming background
  fades/slides in. Trim layer in/out points to each beat to save render time.
- Dim-behind key phrase: full-frame solid scrim (dark ink, opacity 0→88)
  in front of the beat, phrase layers in front of the scrim.

## Effects that earn their cost

- Drop Shadow on cards and book cover (distance ~14, softness ~22).
- Gentle Glow on the single keyword line per beat (threshold ~55,
  radius ~14, intensity ~0.7 — stronger turns Arabic glyphs into blobs).
- Gaussian Blur ~7 on backgrounds for depth separation.
- Book cover entrance: pop scale + rotationY from −26° settling to 0.

## Known losses to fix in finals

- Animated counters/meters exported as static layers freeze (the energy
  meter sat at 82 then jumped to 16). Export meter states and crossfade
  in small steps, or keyframe a mask/clip so the level drains gradually.
- Character micro-motion (bobbing, floating cards) must be re-keyframed
  per layer; add gentle ±5–9px float keys so nothing sits dead still.

## Style anchors (Antidote)

Dark hub `#0F071C`, cream `#F2DEC8`, yellow `#F6C927`, purple `#6E35AE`,
coral `#E84A7F`, orange `#F37324`, green `#2BB673`, ink `#1C1421`.
Tilted yellow ribbon tags, white polaroid cards, RTL layout with the
protagonist on the right, cards revealed right-to-left, a visual beat
every 2.5–4.5s, Lucide icons only (ISC), no voiceover — on-screen text
carries the meaning.
