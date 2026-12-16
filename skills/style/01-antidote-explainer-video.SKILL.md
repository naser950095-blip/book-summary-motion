---
name: antidote-explainer-video
description: Produce animated book-summary and concept-explainer videos in the Antidote visual storytelling style using code (HTML/CSS/SVG with Playwright/Chromium, Remotion, Motion Canvas, or programmatic 2D scene graphs with FFmpeg). Use whenever the user asks to script, storyboard, compile, or render an educational explainer, book summary, psychology or productivity breakdown, or chapter-based animated video using flat vector props, a spatial hub roadmap, dim-behind typography scrims, and virtual 2D camera choreography in Arabic (RTL) or English (LTR).
---

# Antidote Explainer Video

Build high-retention animated book summaries and concept explainers driven by deterministic 2D camera choreography, multi-surface color coding, flat vector character pose states, tactile yellow ribbon tags, and synchronized visual micro-beats every 2.5 to 4.5 seconds.

## When to Use

- Producing animated book summaries, philosophy or psychology explainers, or productivity breakdowns by code.
- Converting a topic, book, or long-form script into a structured JSON beat-sheet and programmatic 2D animation scenes.
- Generating Antidote-style explainer scenes in Remotion, HTML5/SVG + Playwright, Motion Canvas, EffectCraft, or custom Python/JS video compilers in Arabic (RTL) or English (LTR).

## 1. Narrative and Script Architecture

Write narration in a calm, empathetic, second-person ("you" / "أنت") mentor voice. Avoid academic stiffness and hyperactive hype. Target **145-155 WPM** in English or **125-135 WPM** in conversational White Arabic (لهجة بيضاء بسيطة) or accessible Modern Standard Arabic.

Structure every full-length episode (8-18 minutes) into four macro phases:

1. **Zero-Delay Hook (0:00-0:50)**
   - Enter on Frame 1 with the core visual diagram or book cover. Never add a channel logo bumper.
   - State the central thesis or warning quote within the first 12 seconds.
   - Drop immediately into a relatable 4-beat everyday micro-story ("Think about your last week: your boss... a friend... the group chat... your phone...").
   - Reframe guilt into empathy ("This does not happen because you are weak; it happens because you are reliable"), then show how the problem spills across multiple life domains.

2. **Distilled Mantra and Spatial Hub Roadmap (0:50-2:05)**
   - Condense the philosophy into a 2-4 word mantra (e.g., `LESS BUT BETTER`) paired with a 2-branch causal rule (`do what matters` -> `Stop X` / `Start Y`).
   - Introduce the **Master Spatial Hub**: 4 to 7 circular domain nodes arranged on a dashed oval orbit.
   - Pan the virtual camera node-by-node around the orbit, revealing a 1-sentence problem hook per node via an orthogonal leader line, then zoom out to unify the ring.

3. **Repeatable 5-Beat Chapter Loop (2-3 minutes per chapter)**
   - **Beat A (Hub Zoom-In):** Pan along the dashed orbit to the active chapter node while dimming inactive nodes to `0.35` opacity. Hold 1.5s on the chapter announcement.
   - **Beat B (Time-Stamped Micro-Scenario):** Anchor in a concrete moment ("It is Monday morning and your list has 23 tasks...", "It is 11:00 PM...").
   - **Beat C (Mechanism, Study, or Metaphor):** Explain *why* the behavior happens using a named cognitive bias (`Sunk-Cost Bias`, `Endowment Effect`), a cited empirical study (e.g., split-group price test), or a physical metaphor (e.g., four stove burners, floating head battery, magnet).
   - **Beat D (Concrete Moves and Scripts):** Present numbered tiles (`Move 1..4` or `Habit 1..4`), quantitative threshold sliders (`90% Rule`), side-by-side comparison cards, or exact word-for-word speech-bubble replies.
   - **Beat E (Causal Cliffhanger Bridge):** Link the current chapter's requirement to the next chapter's resource ("Answering that question takes energy, and when you are exhausted saying yes is easier...") before zooming back to the Spatial Hub.

4. **Synthesis Callback Finale (Final 60-90 seconds)**
   - Return to the full Spatial Hub, pop green checkmarks (`✓`) onto every node sequentially, then swap them for tilted yellow concept badges.
   - **Callback Montage:** Replay the exact 4 everyday trigger cards from the 0:15 hook alongside the protagonist's calm, upgraded responses.
   - Close on a single distilled question over the dimmed hub.

Short-form adaptations (60-90s Reels/Shorts) compress this into: **Frame-1 Hook Card (0-5s) -> 3-Card Micro-Scenario (5-20s) -> Visual Metaphor or Threshold Rule (20-50s) -> Dim-Behind Question Callback (50-75s)**.

## 2. Visual Design System and Tokens

Never render an entire video on one flat background. Rotate across **four semantic background surfaces** so viewers feel chapter and cognitive-mode shifts naturally:

```json
{
  "surfaces": {
    "hub_dark": "#0F071C",
    "hub_clutter_scribble": "#231733",
    "night_alert_grid": "#240814",
    "daylight_cream": "#F2DEC8",
    "twilight_gradient": "linear-gradient(180deg, #4A226D 0%, #F0DEC9 100%)",
    "experiment_gradient": "linear-gradient(180deg, #E95981 0%, #F2DEC8 100%)",
    "deep_metaphor_navy": "#091226"
  },
  "accents": {
    "signature_yellow": "#F6C927",
    "node_purple": "#6E35AE",
    "emphasis_coral": "#E84A7F",
    "callout_orange": "#F37324",
    "action_green": "#2BB673",
    "battery_critical": "#E85358",
    "card_white": "#FFFFFF",
    "ink_dark": "#1C1421",
    "ink_light": "#FFFDF9",
    "dim_scrim": "rgba(10, 5, 20, 0.78)"
  }
}
```

### Surface Routing Rules

- Use `hub_dark` for the Master Spatial Hub, high-contrast rhetorical hooks, and overload scenes (layering faint `2px` `#231733` tangled Bezier scribbles behind piles of demands).
- Use `daylight_cream` (`#F2DEC8`) with `#1C1421` dark ink for step-by-step cognitive walkthroughs, checklists, threshold sliders, and side-by-side goal comparisons.
- Use `twilight_gradient` for numbered move overview grids (`Move 1..4`) and `experiment_gradient` or `deep_metaphor_navy` for psychological experiments, philosophical quotes, and mindfulness beats.

### Typography Pairing and Density Caps

Pair an approachable, rounded humanist/marker font (for UI cards, speech bubbles, checklists, and node labels) with a heavy geometric display font (for thesis mantras and dim-behind quotes):

- **English (LTR):**
  - UI / Marker role: `'Shantell Sans', 'Comic Neue', 'Fredoka', sans-serif` (`600-700` weight).
  - Display / Mantra role: `'Montserrat', 'Rubik', sans-serif` (`800-900` weight; optionally pair italic serif for small contrast words like `LESS` *`but`* `BETTER`).
- **Arabic (RTL):**
  - UI / Friendly role: `'Readex Pro', 'Baloo Bhaijaan 2', 'Tajawal', sans-serif` (`600-700` weight).
  - Display / Mantra role: `'Cairo', 'IBM Plex Sans Arabic', sans-serif` (`800-900` weight, `line-height: 1.38`, `letter-spacing: 0`).

Enforce strict on-screen text budgets:

- **Ribbon tags and node titles:** 1 to 4 words (`36px-48px` at `1080p`).
- **Speech bubbles and card captions:** 3 to 10 words (`32px-42px`).
- **Full-screen scrim questions or quotes:** Maximum 18 words (`54px-76px`), revealed phrase-by-phrase in sync with speech. Never render paragraph blocks.

## 3. Signature Visual Components (Code Primitives)

Implement scenes by composing these nine reusable parameterized components rather than inventing ad-hoc layouts:

1. **`SpatialHubRing`**
   - Place `N` circular nodes (`radius: 95px`, fill `#6E35AE`, stroke `3px solid #FFFFFF`) around an ellipse (`cx: 960, cy: 520, rx: 520, ry: 310` on `1920x1080`) connected by an SVG dashed ellipse (`stroke: #F6C927`, `stroke-width: 5`, `stroke-dasharray: "18 14"`).
   - Place lowercase/friendly white node titles directly below each circle.
   - For node callouts, draw an orthogonal `#F37324` leader line (`6px` origin dot on node edge -> `45deg` diagonal segment -> horizontal underline) and reveal bold `#F37324` summary text above the underline.

2. **`DimBehindScrim` (Focus Overlay)**
   - Never cut to a blank slide for a key question, contrast, or takeaway. Keep the active visual scene visible underneath, fade in a full-frame `rgba(10, 5, 20, 0.78)` scrim over `300ms`, and animate high-contrast `#F6C927`, `#E84A7F`, or `#FFFDF9` text on top.
   - For causal chains or mindset flips, stack statements vertically connected by animated `#F6C927` downward arrows (`What do I have to give up?` -> downward arrow -> `What should I invest in?`).

3. **`PolaroidVignetteCard`**
   - Square or `4:3` rounded card (`background: #FFFFFF`, `padding: 14px 14px 44px 14px`, `border-radius: 26px`, `box-shadow: 0 12px 28px rgba(0,0,0,0.22)`), rotated slightly (`-4deg` to `+4deg`) for organic warmth.
   - Attach floating circular corner badges (`#2BB673` checkmark, `#E84A7F` notification count pill, or `#F6C927` bell) that pop in on beat.

4. **`TiltedRibbonTag`**
   - Rectangular badge (`background: #F6C927`, `color: #1C1421`, `border: 2.5px solid #1C1421`, `padding: 8px 20px`, `transform: rotate(-3deg)`) used to label metaphors (`FAMILY`, `WORK`, `ENDOWMENT EFFECT`, `the big PICTURE`).

5. **`AuthorityCutout`**
   - When citing an author, scientist, or philosopher, place a clean cutout portrait on the left/right third with a hard solid `#F6C927` offset sticker backing (`drop-shadow(-10px -6px 0px #F6C927)`) and two stacked `-3deg` yellow name ribbons overlapping the shoulder.

6. **`MoveFlipTile`**
   - Introduce multi-step frameworks as a horizontal row of `3-4` rounded yellow squares (`#F6C927`, `border-radius: 28px`) displaying a white hand-drawn spiral placeholder beneath `move 1..4` headers.
   - To enter a move, pan/zoom the camera onto that tile (`scale: 1.55`) and crossfade/flip the spiral into the move's custom illustration.

7. **`ThresholdBar` and `InteractiveChecklist`**
   - `ThresholdBar`: Rounded horizontal track (`width: 1200px`, `height: 84px`, `fill: #F9E6B3`, `stroke: 2.5px solid #1C1421`), vertical threshold marker (`90% RULE`), and an animated `#1C1421` triangle pointer below the bar that slides smoothly between score positions (`60%` -> snaps to `0%` -> triggers `"NO!"` speech bubble).
   - `InteractiveChecklist`: Rounded white sheet (`width: 680px`, `border-radius: 24px`) listing `7-9` concrete tasks + `"+14 tasks"` footer, animated gold stars popping sequentially down the list, and an `#F37324` pointing-hand cursor sliding vertically between rows.

8. **`ComicSplitPanel`**
   - Slice the `1920x1080` viewport into 2 or 3 simultaneous lifestyle vignettes separated by angled (`82deg`) `5px` `#F6C927` divider lines. Reveal panels sequentially on consecutive clauses ("one more email... one more episode... one more scroll") and bridge them with a single shared speech bubble.

9. **`CharacterPoseActor` and `SilhouetteCrowd`**
   - Represent the protagonist using clean flat-vector pose layers (`overwhelmed`, `desk_slumped`, `thinking_chin`, `confident_crossed_arms`, `calm_laptop`) with warm shading and zero skeletal lip-sync.
   - Render secondary demanding people (colleagues, crowd groups) as flat solid `#FFFFFF` or `#181024` silhouettes so visual focus never splinters.
   - Attach state indicators directly around the protagonist (e.g., floating battery bar above head draining to `#E85358`, horseshoe magnet behind shoulders, or yellow speech/thought bubbles).

## 4. Camera, Motion, and Pacing Physics

95% of motion in this style comes from **virtual 2D camera choreography and crisp transform states**, making it fast and deterministic to render in code.

### Determinism Rule

Drive every animation purely as a pure function of `frame` and `fps` (`t = frame / fps`). Never use CSS `@keyframes`, `transition`, `setTimeout`, or `requestAnimationFrame` wall-clock timers inside headless browser frame capture (Playwright/Puppeteer/Remotion), or frames will desynchronize under load.

### Timing and Easing Standards

| Motion Type | Duration | Easing / Spring | Parameters |
| :--- | :--- | :--- | :--- |
| **Virtual Camera Pan / Zoom** | `550ms-750ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | Interpolate `(camX, camY, camScale)` over a persistent `3840x2160` or SVG scene |
| **Badge / Bubble Pop-In** | `260ms-320ms` | Spring overshoot | `scale: 0 -> 1.12 -> 1.0`, `opacity: 0 -> 1` |
| **Card Entrance** | `350ms-420ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | `translateY(48px -> 0)`, `rotate(0deg -> targetTilt)` |
| **Character Slide-In** | `380ms-450ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | `translateY(80px -> 0)` from bottom frame edge |
| **SVG Arrow / Strike Draw** | `320ms-450ms` | Ease-out cubic | Animate `stroke-dashoffset` from `pathLength` to `0` |
| **Dim-Behind Scrim Fade** | `280ms-350ms` | Linear / Ease-out | `opacity: 0 -> 0.78` while freezing or slowing background props |

### Micro-Cadence Rule (2.5s to 4.5s Beat Clock)

Never hold a completely static frame longer than **4.5 seconds**. When a base composition stays on screen for 15-25 seconds, schedule incremental sub-beats every `2.5s-4.5s` locked to spoken trigger words:

- `t+0.0s`: Base card or character enters.
- `t+2.8s`: Tilted yellow ribbon tag pops onto prop.
- `t+5.5s`: SVG arrow draws to secondary consequence label.
- `t+8.5s`: `DimBehindScrim` fades in with rhetorical question.
- `t+12.0s`: Camera zooms out (`scale: 1.0 -> 0.65`) to reveal side-by-side comparison card.

## 5. End-to-End Code Production Workflow

### Step 1: Audio-First Beat-Sheet Compilation

Generate or ingest the voiceover audio **before** finalizing frame counts, then extract word-level timestamps (via Whisper/ASR alignment or TTS timepoints). Compile the script into a declarative `beats.json` spec:

```json
{
  "fps": 30,
  "width": 1920,
  "height": 1080,
  "direction": "rtl",
  "chapters": [
    {
      "id": "ch1_mind",
      "surface": "daylight_cream",
      "beats": [
        {
          "id": "b01_hub_zoom",
          "startSec": 125.0,
          "endSec": 127.4,
          "surface": "hub_dark",
          "camera": { "from": [960, 540, 1.0], "to": [960, 220, 2.15] },
          "component": "SpatialHubRing",
          "props": { "activeNode": "mind", "inactiveOpacity": 0.35 }
        },
        {
          "id": "b02_todo_overload",
          "startSec": 127.4,
          "endSec": 136.0,
          "surface": "daylight_cream",
          "component": "CharacterWithChecklist",
          "subBeats": [
            { "atSec": 129.2, "action": "popStarsSequential", "count": 9 },
            { "atSec": 133.5, "action": "movePointerHand", "rows": [0, 4, 2] }
          ]
        }
      ]
    }
  ]
}
```

### Step 2: RTL (Arabic) Adaptation Rules

When `"direction": "rtl"` is active:

1. Set `dir="rtl"` and explicit Arabic font stacks on all SVG `<text>` / HTML containers; verify HarfBuzz/Chromium Arabic shaping (connected glyphs, never disconnected isolated letters).
2. Mirror spatial flow right-to-left: place the protagonist or `AuthorityCutout` on the **right** third and checklists/cards on the **left** two-thirds; reveal `Move 1..4` tiles and `ComicSplitPanel` slices from **right to left**; traverse the `SpatialHubRing` counter-clockwise or clockwise starting from `12 o'clock` toward `2 o'clock` / `10 o'clock` consistently.
3. Mirror causal horizontal arrows (`A <- B` becomes right-to-left `من السبب -> إلى النتيجة` pointing left). Keep universal icons (clock hands, checkmarks `✓`, question marks `؟`) properly oriented for Arabic (`؟` mirrored).

### Step 3: Rendering Stack Execution

Use the project's existing renderer if present; otherwise default to **HTML5/SVG Scene Renderer + Playwright Headless Frame Stepping + FFmpeg**:

1. Expose `window.seekToFrame(frameIndex)` in the HTML scene harness so every transform, SVG `stroke-dashoffset`, opacity, and camera matrix updates synchronously, then await `document.fonts.ready`.
2. Capture frames sequentially or across parallel worker shards (`PNG` or raw `RGBA` piped directly into `ffmpeg -f rawvideo -pix_fmt rgba -s 1920x1080 -r 30 -i -`).
3. Mix audio in FFmpeg with clean loudness hierarchy:
   - Voiceover normalized to **`-14 LUFS`** (`true peak <= -1.5 dBTP`).
   - Warm minimalist lo-fi / acoustic background bed ducked to **`-26 LUFS`** under speech.
   - Subtle tactile UI SFX (`-22 LUFS`, max `150ms` duration): soft felt pop on badges, gentle low-pass whoosh on Hub camera pans, crisp chalk tick on checkmarks.
   - Encode final output: `-c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart`.

### Step 4: Automated Visual and Timing QA Gate

Before delivering any rendered video or scene package, run an automated check across sampled midpoint frames of every beat:

- [ ] **Safe Margins:** All text and badges stay within `[80px..1840px]` horizontally and `[60px..1020px]` vertically (reserve bottom-left `[40px..180px, 900px..1040px]` if a channel watermark bug is active).
- [ ] **Zero Collisions:** Bounding boxes (`getBoundingClientRect()`) of active speech bubbles, ribbon tags, and character heads never overlap unintentionally.
- [ ] **Contrast Floor:** Body and headline text meets WCAG contrast `>= 4.5:1` against its immediate surface or `DimBehindScrim`.
- [ ] **Beat Cadence:** Zero consecutive static intervals `> 4.5s` (`mean pixel diff == 0` for `> 135` frames at `30fps` fails validation).
- [ ] **Arabic Shaping Check (RTL):** Zero `.notdef` tofu glyphs and zero unjoined Arabic characters.

## 6. Gotchas and Anti-Patterns

- **Cutting to blank text slides:** Losing the underlying visual context breaks spatial memory. Always fade `DimBehindScrim` (`rgba(10, 5, 20, 0.78)`) over the current scene for rhetorical questions and summary rules.
- **Over-animating characters:** Lip-syncing or complex limb puppeteering looks uncanny in code-generated 2D video. Swap clean flat-vector pose states and animate the *camera, props, badges, and metaphors* around the character.
- **Cluttering secondary characters:** Drawing full facial details and multi-color outfits on crowd members steals focus from the protagonist. Render secondary crowds as crisp single-color flat silhouettes.
- **Monotone dark background:** Staying on `#0F071C` for 15 minutes induces viewer fatigue. Alternate deliberately between `hub_dark`, `daylight_cream`, and soft duotone gradients at chapter/mode boundaries.
- **Guessing beat durations without audio timestamps:** Fixed `5.0s` timers drift out of sync with speech immediately. Always align `startSec`, `endSec`, and `subBeats` to measured TTS/voiceover word timestamps.
