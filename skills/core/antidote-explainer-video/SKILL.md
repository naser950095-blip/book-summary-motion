---
name: antidote-explainer-video
description: Produce animated book-summary and concept-explainer videos in the Antidote visual storytelling style using code. In this repository the series has no voiceover for now (music and sound effects are allowed), runs 8-18 minutes, built with Python/Pillow, Remotion and EffectCraft together, each at full strength (Pillow plates and QA, Remotion animated Arabic type and data-driven timing, EffectCraft 2.5D camera and finishing); HTML/SVG + Playwright and Motion Canvas are not used. Use whenever the user asks to script, storyboard, compile, or render an educational explainer, book summary, psychology or productivity breakdown, or chapter-based animated video using flat vector props, a spatial hub roadmap, dim-behind typography scrims, and virtual 2D camera choreography in Arabic (RTL) or English (LTR).
---

# Antidote Explainer Video

Build high-retention animated book summaries and concept explainers driven by deterministic 2D camera choreography, multi-surface color coding, flat vector character pose states, tactile yellow ribbon tags, and synchronized visual micro-beats every 2.5 to 4.5 seconds.

## When to Use

- Producing animated book summaries, philosophy or psychology explainers, or productivity breakdowns by code.
- Converting a topic, book, or long-form script into a structured JSON beat-sheet and programmatic 2D animation scenes.
- Generating Antidote-style explainer scenes with Python/Pillow, Remotion and EffectCraft together (`rules/PIPELINE.md`), in Arabic (RTL) or English (LTR).


## Project adaptation (book-summary-motion) — read first

This skill was written from a narrated long-form Antidote episode. The series in this repository
differs, and these points override anything below:

| Topic | This series |
|---|---|
| Reference role | **Antidote is the baseline, not the target.** Keep its clarity, calm and hub map; beat it in visual editing (cuts, transitions, 2.5D camera, depth, Arabic kinetic type, pacing over 8–18 min) per `rules/VISUAL-EDITING.md`. Where this skill and that file differ on editing, that file wins. |
| Sound | **No voiceover for now** (planned later). Music and sound effects are allowed, never AI-generated; rules in `stages/09-sound/SOUND.md`. On-screen Arabic text carries the meaning and the video must work with sound off. |
| Length | **8–18 minutes** per book: the long-form structure in §1, built as scenes of roughly 15–60 s. |
| Clock | **Reading time**, not speech: hold ≥ 0.5 s + 0.45 s × words (`rules/ARABIC-TYPOGRAPHY.md` §8). |
| Build | Three tools together, each at full strength (`rules/PIPELINE.md`): Python/Pillow makes the static plates and the layer manifest and runs frame QA (`skills/core/pillow-asset-factory/SKILL.md`, `skills/core/pillow-frame-qa/SKILL.md`); Remotion animates Arabic text, counters, charts and data-driven templates and renders transparent planes and fast drafts (`skills/core/remotion-arabic-motion/SKILL.md`); EffectCraft places both in 2.5D, adds camera, depth, light, transitions and effects and renders the master (`skills/core/book-summary-25d-playbook/SKILL.md`, `skills/core/effectcraft-handoff/SKILL.md`). |
| Arabic text | Shaped by Remotion (Chromium/HarfBuzz) for animated text and by Pillow + libraqm for text baked into images; the two matched in the 2026-12-16 shaping test. Never native EffectCraft text until its own shaping test passes. Never split into letters. |
| Icons and images | Sourced per `stages/06-assets/VISUAL-ASSETS.md` (the four icon sets with no preferred set, built via `tools/icons/build_icons.js`; a specific subject gets a real photo, drawing or generated image, never a generic icon). That file wins. |
| Work method | Every production task (element design, AniCraft motion, Pillow plates and Remotion text, EffectCraft montage) is worked in repeated rounds, at least two, with a written self-check at the end of each and frame-based visual verification, per `rules/ROUNDS.md`; no delivery with a known fixable defect, and the delivery names the weakest element. That file wins. |
| Tokens | Colours, scrim, motion and depth values live in `rules/DESIGN-SYSTEM.md`; that file wins. |
| Output | 1920×1080, 30 fps; checks in `rules/QUALITY-STANDARDS.md`; scene shapes in `rules/SCENE-TEMPLATES.md`. |
| Templates | Every scene takes one template from the library in `rules/SCENE-TEMPLATES.md` (structural T1, T2, T6; visual T4, T5, T7–T24) or a free composition `TX<n>` (§1.1 there) when it carries the idea better, chosen in the video map before any scene brief. No template in two consecutive scenes; the map rules are in §2 of that file. That file wins over the component list in §3 below. |
| Rule layers | Every rule here is `[binding]`, `[guideline]` or `[creative]` per `rules/RULE-LAYERS.md`. In this skill the on-screen text budgets (§2), the determinism rule (§4) and reading time are binding; surface routing, components, timing values and the micro-cadence example are guidelines; the visual idea is creative. |

## 1. Narrative and Script Architecture

Write the on-screen text in a calm, empathetic, second-person ("أنت") mentor voice, in accessible Modern Standard Arabic. Avoid academic stiffness and hyperactive hype. Because nothing is spoken, every line must be short enough to read in its hold time (see the adaptation table above) and must make sense without sound.

This series uses the long-form structure below (8-18 minutes, binding) as vocabulary, not a template: 3–6 chapters of 2–3 minutes and the A–E beats are the default (`[guideline]`), and the script stage decides the chapters, their order and their inner build per book and genre, with a written reason at gate 1 (`skills/core/script-and-scenes/SKILL.md`, which wins over this section on structure). A chapter is several scenes, not one. Scene templates for each phase: `rules/SCENE-TEMPLATES.md`.

1. **Zero-Delay Hook (0:00-0:50)**
   - Enter on Frame 1 with the core visual diagram or book cover. Never add a channel logo bumper.
   - State the central thesis or warning quote within the first 12 seconds.
   - Drop immediately into a relatable 4-beat everyday micro-story (cards for: your boss... a friend... the group chat... your phone...).
   - Reframe guilt into empathy ("This does not happen because you are weak; it happens because you are reliable"), then show how the problem spills across multiple life domains.

2. **Distilled Mantra and Spatial Hub Roadmap (0:50-2:05)**
   - Condense the philosophy into a 2-4 word mantra (e.g., `LESS BUT BETTER`) paired with a 2-branch causal rule (`do what matters` -> `Stop X` / `Start Y`).
   - Introduce the **Master Spatial Hub**: 4 to 7 circular domain nodes arranged on a dashed oval orbit.
   - Pan the virtual camera node-by-node around the orbit, revealing a 1-sentence problem hook per node via an orthogonal leader line, then zoom out to unify the ring.

3. **Repeatable 5-Beat Chapter Loop (2-3 minutes per chapter)**
   - **Beat A (Hub Zoom-In):** Pan along the dashed orbit to the active chapter node while dimming inactive nodes to `0.35` opacity. Hold 1.5s on the chapter announcement.
   - **Beat B (Time-Stamped Micro-Scenario):** Anchor in a concrete moment ("It is Monday morning and your list has 23 tasks...", "It is 11:00 PM..."). In this series the moment embodies an idea from the book and adds no information: every number, fact and study on screen comes from the summary txt alone, so an invented moment carries no number that is not in it (`skills/core/script-and-scenes/SKILL.md` S3).
   - **Beat C (Mechanism, Study, or Metaphor):** Explain *why* the behavior happens using a named cognitive bias (`Sunk-Cost Bias`, `Endowment Effect`), a cited empirical study (e.g., split-group price test), or a physical metaphor (e.g., four stove burners, floating head battery, magnet).
   - **Beat D (Concrete Moves and Scripts):** Present numbered tiles (`Move 1..4` or `Habit 1..4`), quantitative threshold sliders (`90% Rule`), side-by-side comparison cards, or exact word-for-word speech-bubble replies.
   - **Beat E (Causal Cliffhanger Bridge):** Link the current chapter's requirement to the next chapter's resource ("Answering that question takes energy, and when you are exhausted saying yes is easier...") before zooming back to the Spatial Hub.

4. **Synthesis Callback Finale (Final 60-90 seconds)**
   - Return to the full Spatial Hub, pop green checkmarks (`✓`) onto every node sequentially, then swap them for tilted yellow concept badges.
   - **Callback Montage:** Replay the exact 4 everyday trigger cards from the 0:15 hook alongside the protagonist's calm, upgraded responses.
   - Close on a single distilled question over the dimmed hub.

Short-form adaptations (60-90s Reels/Shorts) compress this into: **Frame-1 Hook Card (0-5s) -> 3-Card Micro-Scenario (5-20s) -> Visual Metaphor or Threshold Rule (20-50s) -> Dim-Behind Question Callback (50-75s)**.

## 2. Visual Design System and Tokens

Never render an entire video on one flat background. Rotate across semantic background surfaces so viewers feel chapter and cognitive-mode shifts naturally. The surface and accent tokens (hex values, scrim colour and opacity, and which colours may be used as text on which surface) are defined once in `rules/DESIGN-SYSTEM.md`; do not copy them here.

### Surface Routing Rules

- Use `hub_dark` for the Master Spatial Hub, high-contrast rhetorical hooks, and overload scenes (layering faint `2px` `#231733` tangled Bezier scribbles behind piles of demands).
- Use `daylight_cream` (`#F2DEC8`) with `#1C1421` dark ink for step-by-step cognitive walkthroughs, checklists, threshold sliders, and side-by-side goal comparisons.
- Use `twilight_gradient` for numbered move overview grids (`Move 1..4`) and `experiment_gradient` or `deep_metaphor_navy` for psychological experiments, philosophical quotes, and mindfulness beats.

### Typography Pairing and Density Caps

Arabic fonts, sizes, line height, spacing, line breaking and text animation follow `rules/ARABIC-TYPOGRAPHY.md`; Arabic needs larger sizes than the English values below.

- **English (LTR), reference only:**
  - UI / Marker role: `'Shantell Sans', 'Comic Neue', 'Fredoka', sans-serif` (`600-700` weight).
  - Display / Mantra role: `'Montserrat', 'Rubik', sans-serif` (`800-900` weight).

Strict on-screen text budgets (word counts apply to Arabic too):

- **Ribbon tags and node titles:** 1 to 4 words.
- **Speech bubbles and card captions:** 3 to 10 words.
- **Full-screen scrim questions or quotes:** Maximum 18 words, revealed phrase by phrase, each phrase held for its reading time. Never render paragraph blocks.

## 3. Signature Visual Components (Code Primitives)

Numeric values below (sizes, radii, strokes, tilts, shadows) are kept in `rules/DESIGN-SYSTEM.md` §6, and shadows follow the one key light and the shadow tokens in §5 there; those win if anything here differs.

Implement scenes by composing these nine reusable parameterized components rather than inventing ad-hoc layouts. The components are building blocks; which composition a scene uses comes from its template in `rules/SCENE-TEMPLATES.md`, and many templates there add elements beyond these nine:

1. **`SpatialHubRing`**
   - Place `N` circular nodes (`radius: 95px`, fill `#6E35AE`, stroke `3px solid #FFFFFF`) around an ellipse (`cx: 960, cy: 520, rx: 520, ry: 310` on `1920x1080`) connected by an SVG dashed ellipse (`stroke: #F6C927`, `stroke-width: 5`, `stroke-dasharray: "18 14"`).
   - Place short friendly white node titles directly below each circle (size token `t-label`, 46 px Readex Pro 600 at 1080p, `rules/ARABIC-TYPOGRAPHY.md` §3).
   - For node callouts, draw an orthogonal `#F37324` leader line (`6px` origin dot on node edge -> `45deg` diagonal segment -> horizontal underline) and reveal bold `#F37324` summary text above the underline.

2. **`DimBehindScrim` (Focus Overlay)**
   - Never cut to a blank slide for a key question, contrast, or takeaway. Keep the active visual scene visible underneath, fade in a full-frame `#0A0514` scrim (78% over dark surfaces, 88% over cream) over `300ms`, and animate `#F6C927` or `#FFFDF9` text on top. `#E84A7F` on the scrim is for a single large key word only (it fails 4.5:1 over cream; see `rules/DESIGN-SYSTEM.md`).
   - For causal chains or mindset flips, stack statements vertically connected by animated `#F6C927` downward arrows (`What do I have to give up?` -> downward arrow -> `What should I invest in?`).

3. **`PolaroidVignetteCard`**
   - Square or `4:3` rounded card (`background: #FFFFFF`, `padding: 14px 14px 44px 14px`, `border-radius: 26px`, shadow token `shadow-near` from `rules/DESIGN-SYSTEM.md` §5), rotated slightly (`-4deg` to `+4deg`) for organic warmth.
   - Attach floating circular corner badges (`#2BB673` checkmark, `#E84A7F` notification count pill, or `#F6C927` bell) that pop in on beat.

4. **`TiltedRibbonTag`**
   - Rectangular badge (`background: #F6C927`, `color: #1C1421`, `border: 2.5px solid #1C1421`, `padding: 8px 20px`, `transform: rotate(-3deg)`) used to label metaphors (`FAMILY`, `WORK`, `ENDOWMENT EFFECT`, `the big PICTURE`).

5. **`AuthorityCutout`**
   - When citing an author, scientist, or philosopher, place a clean cutout portrait (sourced per `stages/06-assets/VISUAL-ASSETS.md`) on the right third (RTL) with a hard solid `#F6C927` offset sticker backing (token `sticker-offset`: 12 px down-right, the same direction as every shadow, `rules/DESIGN-SYSTEM.md` §5) and two stacked `-3deg` yellow name ribbons overlapping the shoulder.

6. **`MoveFlipTile`**
   - Introduce multi-step frameworks as a horizontal row of `3-4` rounded yellow squares (`#F6C927`, `border-radius: 28px`) displaying a white hand-drawn spiral placeholder beneath `move 1..4` headers.
   - To enter a move, pan/zoom the camera onto that tile (`scale: 1.55`) and crossfade/flip the spiral into the move's custom illustration.

7. **`ThresholdBar` and `InteractiveChecklist`**
   - `ThresholdBar`: Rounded horizontal track (`width: 1200px`, `height: 84px`, `fill: threshold_track` (`#F9E6B3`), `stroke: 2.5px solid #1C1421`), vertical threshold marker (`90% RULE`), and an animated `#1C1421` triangle pointer below the bar that slides smoothly between score positions (`60%` -> snaps to `0%` -> triggers `"NO!"` speech bubble).
   - `InteractiveChecklist`: Rounded white sheet (`width: 680px`, `border-radius: 24px`) listing `7-9` concrete tasks + `"+14 tasks"` footer, animated gold stars popping sequentially down the list, and an `#F37324` pointing-hand cursor sliding vertically between rows.

8. **`ComicSplitPanel`**
   - Slice the `1920x1080` viewport into 2 or 3 simultaneous lifestyle vignettes separated by angled (`82deg`) `5px` `#F6C927` divider lines. Reveal panels sequentially on consecutive clauses ("one more email... one more episode... one more scroll") and bridge them with a single shared speech bubble.

9. **`CharacterPoseActor` and `SilhouetteCrowd`**
   - Represent the protagonist using clean flat-vector pose layers (`overwhelmed`, `desk_slumped`, `thinking_chin`, `confident_crossed_arms`, `calm_laptop`) with warm shading and zero skeletal lip-sync.
   - Render secondary demanding people (colleagues, crowd groups) as flat solid `card_white` or `silhouette_dark` silhouettes so visual focus never splinters.
   - Every recurring character has a character sheet approved before its first scene (`rules/STYLE-GUIDE.md` §6, `stages/06-assets/character-sheet.md`): proportions, colours, views, poses and expressions; "warm shading" means the one flat form-shading tone of `rules/STYLE-GUIDE.md` §3.
   - Attach state indicators directly around the protagonist (e.g., floating battery bar above head draining to `#E85358`, horseshoe magnet behind shoulders, or yellow speech/thought bubbles).

## 4. Camera, Motion, and Pacing Physics

95% of motion in this style comes from **virtual 2D camera choreography and crisp transform states**, making it fast and deterministic to render in code.

### Determinism Rule

Drive every animation purely as a pure function of `frame` and `fps` (`t = frame / fps`). Never use CSS `@keyframes`, `transition`, `setTimeout`, or `requestAnimationFrame` wall-clock timers inside headless browser frame capture (Playwright/Puppeteer/Remotion), or frames will desynchronize under load.

### Timing and Easing Standards

| Motion Type | Duration | Easing / Spring | Parameters |
| :--- | :--- | :--- | :--- |
| **Virtual Camera Pan / Zoom** | `550ms-750ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | In this series: EffectCraft 3D camera dolly/pan (see playbook); in Remotion 2D drafts and templates, interpolate `(camX, camY, camScale)` over a persistent scene |
| **Badge / Bubble Pop-In** | `260ms-320ms` | Spring overshoot | `scale: 0 -> 1.12 -> 1.0`, `opacity: 0 -> 1` |
| **Card Entrance** | `350ms-420ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | `translateY(48px -> 0)`, `rotate(0deg -> targetTilt)` |
| **Character Slide-In** | `380ms-450ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | `translateY(80px -> 0)` from bottom frame edge |
| **SVG Arrow / Strike Draw** | `320ms-450ms` | Ease-out cubic | Animate `stroke-dashoffset` from `pathLength` to `0` |
| **Dim-Behind Scrim Fade** | `280ms-350ms` | Linear / Ease-out | `opacity: 0 -> 0.78` (0.88 over cream) while freezing or slowing background props |

EffectCraft equivalents of these curves (`keys.setEase` influence and speed) are in `rules/DESIGN-SYSTEM.md` §2; in Remotion the same four numbers go straight into `Easing.bezier(x1, y1, x2, y2)`.

### Micro-Cadence Rule (2.5s to 4.5s Beat Clock)

Never hold a completely static frame longer than **4.5 seconds**. When a base composition stays on screen for 15-25 seconds, schedule incremental sub-beats every `2.5s-4.5s`, placed where the viewer has finished reading the previous text (reading time, not speech, sets the clock). A text line still being read is never cut short to hit a beat; the beat comes from the camera or props instead:

- `t+0.0s`: Base card or character enters.
- `t+2.8s`: Tilted yellow ribbon tag pops onto prop.
- `t+5.5s`: SVG arrow draws to secondary consequence label.
- `t+8.5s`: `DimBehindScrim` fades in with rhetorical question.
- `t+12.0s`: Camera zooms out (`scale: 1.0 -> 0.65`) to reveal side-by-side comparison card.

## 5. End-to-End Code Production Workflow

### Step 1: Text-First Beat-Sheet Compilation

There is no voiceover to align to (music and effects follow the picture, `stages/09-sound/SOUND.md`). Write the approved Arabic script as on-screen lines first, count the words in each line, and give each line its reading-time hold (`rules/ARABIC-TYPOGRAPHY.md` §8). Beat start and end times come from those holds plus transition times. Compile the result into a declarative `beats.json` spec per scene:

```json
{
  "fps": 30,
  "width": 1920,
  "height": 1080,
  "direction": "rtl",
  "voiceover": "none",
  "scene": "s02_pain_is_part_of_life",
  "beats": [
    {
      "id": "b01_hub_glance",
      "startSec": 0.0,
      "endSec": 1.4,
      "surface": "hub_dark",
      "camera": { "from": "wide", "to": "node_1", "durationSec": 0.65 },
      "component": "SpatialHubRing",
      "props": { "activeNode": "pain", "inactiveOpacity": 0.35 }
    },
    {
      "id": "b02_micro_scenario",
      "startSec": 1.4,
      "endSec": 6.0,
      "surface": "daylight_cream",
      "component": "PolaroidVignetteCard",
      "text": [{ "line": "<Arabic line>", "words": 6, "holdSec": 3.2 }],
      "subBeats": [
        { "atSec": 3.0, "action": "ribbonPop" },
        { "atSec": 4.6, "action": "badgePop" }
      ]
    }
  ]
}
```

The field names above are the reference shape; the build script that consumes them is outside this repository, so align field names with that script before relying on them (see `rules/SCENE-TEMPLATES.md`).

### Step 2: RTL (Arabic) Adaptation Rules

When `"direction": "rtl"` is active:

1. Animated Arabic: set it in Remotion with `lang="ar"`, `direction: 'rtl'`, letter spacing 0 and the same font file as Pillow (`skills/core/remotion-arabic-motion/SKILL.md`). Arabic inside an image: Pillow + libraqm (`direction="rtl"`, `language="ar"`). Either way verify connected glyphs, never disconnected isolated letters, and run the shaping parity check when a font, weight or size is new.
2. Mirror spatial flow right-to-left: place the protagonist or `AuthorityCutout` on the **right** third and checklists/cards on the **left** two-thirds; reveal `Move 1..4` tiles and `ComicSplitPanel` slices from **right to left**; traverse the `SpatialHubRing` counter-clockwise or clockwise starting from `12 o'clock` toward `2 o'clock` / `10 o'clock` consistently.
3. Mirror causal horizontal arrows so cause sits on the right and the arrow points left to the effect. Do not mirror clock hands, checkmarks `✓`, digits or logos. Use the Arabic question mark `؟` (U+061F) as its own character; never mirror a Latin `?`. Full rules: `rules/ARABIC-TYPOGRAPHY.md` §6 and §9.

### Step 3: Rendering Stack Execution

This series uses three tools together, each at full strength. Who makes which element, the flow per scene and the hand-off contracts are in `rules/PIPELINE.md` §3–§5 and are not restated here. Points specific to this style:

- Character pose states (§3) are Pillow plates; swap poses rather than puppeteer limbs (§6).
- Every animated Arabic line is a Remotion plane (mask or word reveal); never native EffectCraft text.
- Drafts render locally at 720p; finals at 1920×1080, 30 fps, with audio off in EffectCraft. The Colab GPU route for finals is planned but not yet proven (`project/STATUS.md`). Delivery encode commands: `rules/QUALITY-STANDARDS.md` §1.
- Not used by this series: an HTML5/SVG scene captured with Playwright, and Motion Canvas. The determinism rule (§4) applies to all motion code, Remotion included.

### Step 4: Automated Visual and Timing QA Gate

Before delivering any rendered video or scene package, run these checks across sampled midpoint frames of every beat. The full per-scene and pre-export checklist is `rules/QUALITY-STANDARDS.md`:

- [ ] **Safe Margins:** All text and badges stay within `[80px..1840px]` horizontally and `[60px..1020px]` vertically (reserve bottom-left `[40px..180px, 900px..1040px]` if a channel watermark bug is active).
- [ ] **Zero Collisions:** Bounding boxes of active speech bubbles, ribbon tags, and character heads (from the layer manifest, or `getBoundingClientRect()` in HTML) never overlap unintentionally.
- [ ] **Contrast Floor:** Body text meets WCAG contrast `>= 4.5:1` against its immediate surface or `DimBehindScrim` (large display words `>= 3:1`); allowed pairs are listed in `rules/DESIGN-SYSTEM.md`.
- [ ] **Beat Cadence:** Zero consecutive static intervals `> 4.5s` (`mean pixel diff == 0` for `> 135` frames at `30fps` fails validation).
- [ ] **Reading Time:** Every text line stays fully visible for at least its hold time.
- [ ] **Arabic Shaping Check (RTL):** Zero `.notdef` tofu glyphs and zero unjoined Arabic characters.

## 6. Gotchas and Anti-Patterns

- **Cutting to blank text slides:** Losing the underlying visual context breaks spatial memory. Always fade `DimBehindScrim` (`rgba(10, 5, 20, 0.78)`) over the current scene for rhetorical questions and summary rules.
- **Over-animating characters:** Lip-syncing or complex limb puppeteering looks uncanny in code-generated 2D video. Swap clean flat-vector pose states and animate the *camera, props, badges, and metaphors* around the character.
- **Cluttering secondary characters:** Drawing full facial details and multi-color outfits on crowd members steals focus from the protagonist. Render secondary crowds as crisp single-color flat silhouettes.
- **Monotone dark background:** Staying on `#0F071C` for 15 minutes induces viewer fatigue. Alternate deliberately between `hub_dark`, `daylight_cream`, and soft duotone gradients at chapter/mode boundaries.
- **Fixed beat timers:** A flat `5.0s` per beat makes short lines drag and long lines unreadable. Derive every hold from the word count of its text (reading-time formula), then place sub-beats inside it.
- **Letting sound drive the picture:** There is no voiceover yet. Music and effects are cut to the picture; never shorten a line below its reading time to hit a music cue, and never add an effect to every word (`stages/09-sound/SOUND.md`).
