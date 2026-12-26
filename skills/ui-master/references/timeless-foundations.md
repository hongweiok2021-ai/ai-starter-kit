# Timeless Foundations — First-Principles Design Craft

> **Precedence**: Rank 4 reference playbook. Yield to Rank 1 (user prompt), Rank 2 (project design guidelines, if any), and Rank 3 (`references/taste-profile.md`).
> **Purpose**: Distill 100 years of industrial, typographic, cartographic, statistical, cognitive, and interaction-engineering mastery into **binary, falsifiable checks** — zero textbook fluff, zero numeric quotas.
> **Companion UX Laws**: See [foundations/laws-of-ux.md](foundations/laws-of-ux.md) for primary-source cognitive heuristics (Gestalt, Hick, Miller/Cowan, Fitts, Peak-End, Tesler).

---

## 1. Lineage & Binary Tests (Classic → Modern)

| Tradition / Master | Core Idea | Binary Pass/Fail Test on Your Screen |
| --- | --- | --- |
| **Swiss International Style** (Josef Müller-Brockmann, 1950s) | Mathematical grid + asymmetric balance + typographic clarity | Do all paddings/gaps snap to a strict `4px`/`8px` geometric scale (no orphan `7px`, `13px`, `19px`)? Does removing all borders still leave alignment obvious? |
| **Dieter Rams** (Braun, *Ten Principles*) | Honest, unobtrusive, thorough down to the last detail; *less, but better* | Delete one chrome line, badge, or divider at a time: if comprehension does not drop, the element stays deleted. |
| **Jony Ive-Era Apple** (1997–2019) | *Reduction*, *Material Honesty*, *Unibody*, *Clarity / Deference / Depth* | Is chrome receding behind real user content (data, maps, photos)? Are radii concentric (`R_outer = R_inner + padding`)? Zero fake glass reflections or painted noise? |
| **Edward Tufte** (*Quantitative Info*, 1983) | Maximize *Data-Ink Ratio*; eliminate chartjunk; use small multiples | If a sparkline/chart is flattened by an extreme real value (e.g., `30,572,286.8 亩` crushing normal plots to 1px), fix the scale (percentile cap / log / outlier badge) or delete the chart. |
| **Don Norman** (*POET*, 1988) | Affordances, signifiers, natural mapping, immediate feedback, forgiving constraints | Can a touch or keyboard user tell what is interactive **without hovering**? Does every press give visible confirmation within `≤120ms`? Are low-risk actions undoable instead of nagged with modals? |
| **Adobe Spectrum 2** | Two-track geometric spacing + perceptual gray ramps (Leonardo) + 3-tier tokens | Are layout gaps (between regions) clearly larger than component gaps (inside a card/row)? Do `gray-25 → gray-100` surfaces separate without muddy mid-grays? |
| **Invisible Interaction Craft** (Rauno Freiberg & Emil Kowalski) | Frequency dictates motion; direct manipulation is 1:1; interruptible physics | Do 100×/day keyboard shortcuts (`⌘K`, arrows, tab switches) respond at **0ms**? Can a dragged sheet be caught mid-close without jumping? |

---

## 2. Optical Geometry (Math Alone Looks Wrong)

Human eyes misjudge mathematically equal shapes. Correct these six classical illusions before calling any PC or App screen finished:

1. **Concentric Radii (`R_outer = R_inner + padding`)**: An inner thumbnail/button inside a card must never share the outer card's exact radius (corners pinch awkwardly). Example: `14px` card with `4px` inset → `10px` inner image. If `padding >= R_outer`, clamp inner radius to `4–6px` or `0`.
2. **Directional Triangle Centering**: A centered play icon `▶` inside a circle looks shifted left because its visual mass sits near the vertical edge. Offset right by `~6–8%` of icon width (`+1px` to `+2px`).
3. **Circle vs Square Overshoot**: A circular icon/dot drawn at the exact same pixel box as a square looks smaller. Give circular marks `+2–4%` diameter overshoot (or keep icons from one optically balanced family like Lucide / SF Symbols).
4. **Text Baseline & Pill Padding**: CJK + Latin mixed labels look top/bottom uneven if icons align to `top`. Center icons to the cap-height/x-height optical midline; on asymmetric pill buttons with wide uppercase or icons on one side, trim `2px` horizontal padding on the icon side so both edges feel equally weighted.
5. **Tracking by Size & Polarity**:
   - Large Latin display headings (`≥32px`): tighten letter-spacing slightly (`-0.02em` to `-0.04em`).
   - Dark-mode body text: add subtle breathing room (`+0.01em` / `0.2px`) or use `450–500` weight slightly carefully to counter halation; avoid pure `#FFFFFF` on pure `#000000`.
   - CJK body text: stay `0` tracking (never aggressively tighten Chinese glyphs — strokes collide).
   - Small uppercase micro-labels (Latin only): widen tracking (`+0.04em` to `+0.08em`).
6. **Hairline Crispness**: On light surfaces, subtle semi-transparent black strokes (`rgba(0,0,0,0.06–0.09)`) adapt across tinted surfaces cleaner than opaque hex grays; on dark surfaces, use `rgba(255,255,255,0.07–0.10)`.

---

## 3. Color & Contrast Science

1. **Perceptual Ratio Budget** (for balanced PC & App tools):
   - **70–90% Neutrals**: Canvas, cards, sidebars, ink hierarchy, hairline dividers.
   - **5–10% Single Primary Accent**: Primary CTA, active selection, current nav/focus ring. Limit large solid `brand.solid` fills to **≤3 per viewport** (`brand.soft` tints and `brand.text` links remain restrained).
   - **0–5% Semantic Status**: `danger`, `warning`, `info`, `success` — **always paired with a non-color cue** (icon, label, or shape) for color-blind clarity.
   - **<1% Special Effect**: Only when earned by the brief.
2. **Natural Neutral Pairing**: Tint your gray ladder imperceptibly toward the product's domain undertone (`warm-stone`, `sage`, `slate`, `cool-charcoal`) so grays harmonize with brand fills instead of looking sterile or muddy. Never use raw neutral gray text directly over a saturated colored surface — mix tint from that surface's foreground/hue.
3. **Dual Contrast Gate (WCAG 2.1 + APCA)**:
   - WCAG misses polarity asymmetry (especially dark mode & bold orange buttons). Verify **both** WCAG (`≥4.5:1` body text, `≥3:1` large text & UI controls) and APCA (`|Lc| ≥ 60` readable body/buttons) whenever defining tokens.
   - Split **fill** tokens (`brand.solid`) from **text-on-light** tokens (`brand.text`) so bright brand oranges/greens never drop below `4.5:1` on white cards.
4. **Material Honesty vs Mud**: Depth comes from **clear surface luminance steps + tight hairline + subtle offset shadow** (light mode) or **luminance steps + translucent hairline + zero drop shadow** (dark mode). Never stack blurred halos, rainbow borders, or decorative grain to fake depth.

---

## 4. Hierarchy & Rhythm Audit (5-Second Rule)

Run this two-lens scan on every finished screen (distilled from `cdsp-v1` *Hierarchy & Rhythm*):

- **Lens A — Hierarchy (Where does the eye go 1st → 2nd → 3rd?)**:
  1. Exactly **one** unmistakable visual hero per screen/card (e.g., the map canvas, the primary metric in `24–28px/700 tnum`, or the active record).
  2. Within 5 seconds, a first-time user identifies: *where I am*, *what matters most*, and *the one primary next action*.
  3. Never flatten everything to equal size/weight, and never give secondary chrome louder contrast than real data.
  4. **Reversed density test**: Primary focus breathes (`16–24px` separation); supporting metadata sits tight (`4–8px`). If filler breathes while data is squeezed, reverse it.
- **Lens B — Rhythm (Repetition with intentional variation)**:
  1. Equivalent siblings (list rows, table cells, secondary buttons, nav items) share **identical** structure, padding, radius, and icon stroke weight.
  2. Spacing ratio between groups vs inside groups should be **at least 2:1** (`8–12px` inside a group vs `24–32px` between sections — Gestalt Law of Proximity beats box-inside-box borders!).
  3. Zero nested cards (`card inside card`) for ordinary grouping; switch to `L0 canvas → L1 direct row/filter → L2 flat card → internal hairline divider`.

---

## 5. Invisible Interaction Details (Beyond Static Pixels)

1. **Frequency Tax**:
   - `100+/day` (shortcuts, `⌘K`, arrow-key list nav, core tab switches): **0ms / instant**.
   - `10–50/day` (row hover, checkbox toggle, minor expand): color/opacity only, `≤150ms`.
   - `Occasional` (modal, side drawer, bottom sheet, toast): purposeful curve (`emil/*`), fast exit.
   - `Rare / First-time` (empty onboarding, major milestone): earned subtlety only.
2. **Forgiving Hitboxes**: Visual micro-icons (`16–20px`) expand interactive bounds invisibly via padding or `::before` pseudo-element to hit platform targets (`≥44px` touch; `≥28–32px` dense desktop toolbars) without inflating layout spacing.
3. **Pointer-Down Readiness**: High-frequency buttons/tabs respond on press (`:active`), not after `300ms` click delay. On touch, cancel accidental tap if finger drags past scroll threshold.
4. **Opaque Finger Compensation** (Mobile): When dragging sliders, trimming ranges, or moving map vertices, float a live coordinate/value proxy **above** the finger so the user's thumb never hides the target.
5. **Contextual Hover-Intent**: Nested flyout/cascade menus allow diagonal pointer movement toward the submenu (safe triangle / brief close delay `~120ms`) instead of slamming shut the pixel a cursor crosses a sibling row.
6. **Zero Dead Ends**: Every state (`Loading`, `Empty`, `Error`, `Populated`, `Edge`) is designed up front (`foundations/state-coverage.md`), preserves user input on error, and gives one honest recovery action.
