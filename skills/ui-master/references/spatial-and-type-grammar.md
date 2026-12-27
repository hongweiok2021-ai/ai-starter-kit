# Spatial, Balance, Typography & Color Grammar (Whole-Screen Harmony)

> **Precedence**: Rank 4 foundational craft law for **ALL PC Web, Mobile H5, and Native iOS / Android screens**.
> Yield to Rank 1 (user prompt), Rank 2 (existing project design rules, e.g. `page: 14dp`, `min_target: 44dp` and fixed native roles), and Rank 3 (`references/taste-profile.md`).
> **Lineage**: Josef Müller-Brockmann (Swiss Grid), Apple HIG (Layout Margins & Optical Balance), Material 3 (Window Margins & Panes), Adobe Spectrum 2 (Two-Track Geometric Scale), Refactoring UI & Every Layout (Nested Proximity), W3C CLREQ / Ant Design / Arco (CJK Typography), Radix 12-Step / OKLCH / APCA (Perceptual Contrast Ladder).

---

## 0. The Root Cause This File Kills: Local-Correctness / Global-Chaos

AI routinely builds Component A neatly (`14px` margin, `22px` icon), then edits Component B neatly (`20px` margin, `18px` icon), then adds a right-side floating button (`10px` from edge, `38px` circle). **Each piece looks fine alone; together on one screen they look jagged, amateur, and unbalanced.**

**Iron Rule — Global Lock Before Local Pixels**:
Good layout serves **Intuitive Interaction**: at the exact moment a user's intent forms, the next action must already sit where their eye and thumb naturally reach (mental model + contextual placement + low cognitive load). Before editing **any** single widget or section on a screen, read the existing screen's **3 Global Locks** (or establish them first on a new screen):
1. **Shared Outer Edge Rail (`--edge-x`)** — every non-bleed region aligns to the exact same left/right X-rail.
2. **Spacing Ladder & Nesting Inequality** — inner gaps strictly stay smaller than outer gaps.
3. **3-Slot Icon Contract + 4-Tier Ink Ladder + Type Scale** — zero ad-hoc sizes, strokes, or hex grays.

After changing any local widget, **zoom out and audit the entire screen together** — never sign off on a cropped local view.

---

## 1. Screen Edge Rails, Alignment Axes & Visual Balance

### 1.1 One Screen = One Outer Edge Rail (`--edge-x`)
Every non-full-bleed region on the same screen (top bar content, section titles, cards, forms, right-edge floating controls, bottom CTA container) MUST lock to the **exact same left and right edge distance**. Only intentional full-bleed canvases (maps, hero photos, edge-to-edge dividers) touch `0px`.

| Breakpoint / Platform | Standard Outer Edge Rail (`--edge-x`) | Pane / Section Gutter | Notes |
| --- | --- | --- | --- |
| **Native apps with a fixed `14dp` page margin** | **`14dp`** (`scale.spacing.page`) | `12dp` peer / `16–20dp` zone | Rank 2 lock: every section, card, & floating map stack aligns strictly to `14dp` |
| **Compact Mobile** (`< 600px`, iOS HIG / M3) | **`16px`** (airy editorial: `20px`; floor `12px` only for ultra-dense grids) | `12px` card / `20–24px` section | Plus OS safe-area insets (`env(safe-area-inset-*)` / `safeAreaLayoutGuide`) |
| **Medium / Tablet** (`600–1199px`, M3) | **`24px`** | `16px` card / `24px` pane | Split panes share a single `24px` center gutter |
| **Desktop Tool / Workbench** (`≥ 1200px`) | **`24px`** workspace inset (`20–32px` max) | `14–16px` card / `24–32px` zone | Fixed left rail `220–248px`; forms/settings cap `680–840px`; ops tables stay fluid |

- **Symmetry Rule**: Left edge inset MUST equal right edge inset inside the same container (`padding-left === padding-right`). Top and bottom safe breathing around edge-anchored stacks (e.g., floating map buttons from top bar & bottom sheet) must mirror `--edge-x` rather than `6px` on one side and `28px` on the other.

### 1.2 Alignment Axis Budget (Swiss Grid Restraint)
Count every distinct invisible vertical line (`X`-coordinate) where major elements begin or end across the screen:
- **Mobile (`360–430px`)**: keep major vertical alignment axes to **`≤ 4`** (left edge, icon-text indent, right edge, optional 2-col center). Every extra arbitrary indent (`12px`, `14px`, `16px`, `20px`) makes the screen feel "dropped, not engineered."
- **PC Workspace (`1280–1920px`)**: keep major vertical axes to **`≤ 6`** (rail left/right, content left/right, primary split/columns).
- **Zero Jigsaw Rows**: Equivalent sibling cards in the same horizontal grid row must align their top metadata and bottom action footers cleanly — never let Card 1 have a 1-row footer while Card 2 wraps its buttons onto 2 rows because of a 3-character longer label.

### 1.3 Right-Edge / Floating Control & Icon Optical Calibration
Floating map buttons, right-side toolbars, and action icons are the #1 source of "something feels off":
- **Uniform Silhouette Stack**: Vertically stacked edge controls (e.g., locate, layers, zoom, share on iOS/Android maps) MUST share **identical frame width (`40–44dp`)**, **identical corner radius**, **identical distance from screen edge (`--edge-x`)**, and **identical vertical gap (`8–12dp`)**. Never mix a `36dp` circle, a `44dp` square, and a `48dp` pill in one column.
- **Icon-to-Frame Optical Fill Ratio (`45%–52%`)**: Keep the glyph diameter at **45%–52%** of its button frame (e.g., `20dp` icon inside a `40–44dp` button; `16px` icon inside a `32–36px` dense desktop button). Below `38%` looks lost and flimsy; above `60%` feels choked and cramped.
- **Strict 3-Slot Icon Scale per Screen** (ONE icon family, ONE stroke weight `1.75–2px`):
  - **Slot A (Primary Nav / Floating / Topbar)**: `20–22px` (`22dp` nav / `20dp` toolbar in the native example)
  - **Slot B (Card / List Row / Button)**: `16–18px`
  - **Slot C (Inline Meta / Chevron / External Arrow)**: `12–14px`
- **Optical Compensation**: Offset right-pointing triangles (`▶`) `+1–2px` right; give circular marks `+2–4%` diameter parity vs squares; align inline icons to the text cap/x-height midline (never raw `align-items: flex-start`).

### 1.4 Whole-Screen Visual Weight & Single-Voltage Balance
- **Squint Weight Check**: Blur the full screen in your head (or zoom out to 35%): visual ink mass (dark fills, photos, dense text, primary buttons) should distribute calmly along the primary reading path (top-down / F-pattern / hero-canvas + docked chrome), never piling 4 heavy dark blocks in one corner while leaving an orphaned tiny button across a wide blank gap.
- **Single-Voltage Rule (Linear / Stripe)**: At most **1 filled primary CTA** per distinct task band (and `≤ 3` solid `brand.solid` fills visible per viewport). Demote secondary peers to outline/tint/ghost so visual gravity points unmistakably to the main action.
- **Breathing Room Floor**: Keep **30%–45%** of a workspace screen as uncluttered neutral canvas/whitespace (maps/canvases reserve `≥ 60%` unobstructed subject area).

---

## 2. Nested Spacing Law (`内紧外松` Mathematical Inequality)

Uniform spacing (`16px` everywhere) destroys visual grouping; inverted spacing (inner gap > outer gap) makes layouts look broken even when every number is a multiple of `4`.

### 2.1 The Strict Monotonic Inequality
On EVERY screen, spacing MUST expand monotonically from inside out:

```text
Micro (icon↔label, tight badge)         4–6px
  <  Sibling lines (title↔desc, rows)   6–10px
  <  Container inner padding            12–16px (dense) / 16–20px (standard)
  ≤  Peer gap (card↔card)               12–16px (grid)  / 16–24px (stack)
  ≤  Outer screen edge (--edge-x)       14–16px (mobile) / 24px (tablet/PC)
  <  Distinct functional zones          24–32px (mobile) / 28–48px (PC)
```

- **Hard Violation Checks**:
  - **NEVER** make a card's internal vertical gap between lines larger than the card's own padding (`internalGap < cardPadding`).
  - **NEVER** make a card closer to the screen edge than sibling cards are to each other on single-column mobile stacks (`edgeMargin >= siblingGap`, or keep `edgeMargin === 16px` with `siblingGap === 12px`).
  - **NEVER** separate distinct functional zones (e.g., Search Bar → KPI Band → Primary List) with the same tight `8px` gap used inside a card — enforce **at least `2:1` zone-to-internal spacing ratio** (Gestalt Law of Proximity beats adding extra divider lines or card-in-card boxes!).

### 2.2 Heading Proximity Ratio (`上疏下密` ≥ 1.8:1)
A section heading belongs to the content **below** it, not the content above it:
- **`space-above-heading ≥ 1.8 × space-below-heading`** (typical: `24–32px` above, `8–12px` below).
- **Ban symmetric `margin: 16px 0`** on headings — equal top/bottom gaps make the heading float ambiguously between two sections.

### 2.3 Concentric Radii (`R_outer = R_inner + inset`)
When a thumbnail, button, or pill sits nested inside a rounded card/container:
- `R_inner = max(4px, R_outer - inset)` (e.g. `14px` card with `4px` inset → `10px` image; `12px` card with `8px` inset → `4–6px` inner well). Matching identical radii creates awkward pinched corners.

---

## 3. Typography Relations & CJK (Chinese) Science

Upstream Western rules (`65–75ch`, `line-height: 0.9–1.0`, negative tracking) break Chinese UIs because CJK glyphs fill a dense square em-box with no x-height or word spaces.

### 3.1 CJK vs Latin Parameters (W3C CLREQ · AntD · Arco)

| Role | Size (PC / Mobile Web) | Line-Height (CJK) | Weight | Tracking (CJK / Latin) | Rule |
| --- | --- | --- | --- | --- | --- |
| **Hero / KPI Number** | `24–32px` | `1.15–1.25` | `700` | `0` / `-0.02em` | Always `tabular-nums` (`tnum`); never truncate |
| **Page / Modal Title** | `17–20px` | `1.25–1.35` | `600–650` | `0` / `-0.015em` | One unmistakable page anchor |
| **Section / Card Title** | `15–16px` | `1.35–1.45` | `600–650` | `0` | Must stand ≥ 2 steps above body/meta |
| **Body / Primary Copy** | `14–15px` (reading `16px`) | **`1.55–1.70`** | `400` | **`0`** (never tighten CJK!) | Max measure: **`25–38` Chinese chars** (`≤ 40ch` prose) |
| **Meta / Aux / Label** | `12–13px` | `1.40–1.50` | `400–500` | `0` / `+0.02em` | Outdoor mobile notes stay `≥ 13px` |

> If specified by the project, the Rank 2 native role table (`28 / 24 / 17 / 15 / 14 / 13 / 12 / 11.5sp`) overrides the web defaults above; apply the **differentiation & line-length discipline** below identically.

### 3.2 Two-Axis Hierarchy Differentiation Rule (Kill "Mushy" Text)
Whenever two text elements sit adjacent (e.g., Card Title + Description, Label + Value, Section Title + Subtitle), separate them across **at least TWO perceptual axes** — never rely on a barely-visible `1px` size nudge alone:
- **Good**: Title `15px / 650 / L1 Ink` + Body `13.5px / 400 / L2 Ink` (3 axes: size + weight + ink!).
- **Bad**: Title `15px / 500 / #222` + Body `14px / 400 / #333` (looks flat and muddy at a glance).
- **Cap Body Sizes**: Keep non-hero body UI within **3–4 distinct size steps** across the entire screen; use weight and ink tier to create sub-hierarchy rather than inventing `13px / 13.5px / 14px / 14.5px / 15px` soup.
- **Line-Break Hygiene**: Use `text-wrap: balance` on headings, `text-wrap: pretty` on body copy, `line-break: strict` for CJK punctuation, and never let a lone punctuation mark or 1-character orphan dangle awkwardly.

---

## 4. Perceptual Color & 4-Tier Ink Ladder (Radix 12-Step · OKLCH · APCA)

Never invent random gray hex codes per component (`#333`, `#4A4A4A`, `#666`, `#7B7B7B`, `#8C8C8C`). Every screen runs on a **single domain-tinted neutral scale** modeled after Radix 12-Step & OKLCH uniform lightness (`L`):

### 4.1 The 4-Tier Surface Ladder (Clear Luminance Steps, Zero Mud)
1. **Canvas (`L0`, Radix 1)**: Quiet backdrop (`#F5F6F8` / `#F3F4F1` light; deep charcoal dark — never pure `#000`).
2. **Subtle / Rail / Well (`L1`, Radix 2–3)**: Sidebars, input wells, hover states (`ΔL` ~2–4% from Canvas so regions separate without needing thick boxes).
3. **Card / Primary Container (`L2`, Radix 1-elevated)**: Pure `#FFFFFF` on tinted canvas in light mode, framed by a single crisp `1px` hairline (`Radix 6`, `rgba(0,0,0,0.08)`).
4. **Floating / Modal (`L3`)**: Elevated border (`Radix 7`) + soft downward offset shadow (zero blur/halo noise).

### 4.2 The Strict 4-Tier Ink Ladder (Guaranteed Contrast Hierarchy)
| Ink Tier | Semantic Role | APCA Target | WCAG Floor | Rule |
| --- | --- | --- | --- | --- |
| **Ink L1 (Primary)** | Titles, KPI numbers, primary copy | **`|Lc| ≥ 90`** | `≥ 10:1` | Maximum clarity; never pure `#000` on pure `#FFF` in dark/glare-sensitive UI (`#111827` / `#1A251F`) |
| **Ink L2 (Secondary)** | Descriptions, nav items, secondary labels | **`|Lc| ~75`** | `≥ 6.5:1` | Clearly calmer than L1, effortlessly readable without squinting |
| **Ink L3 (Muted / Meta)** | Timestamps, counts, source tags, icons | **`|Lc| ≥ 60`** | **`≥ 4.5:1`** | Lowest tier allowed for readable text; never drop below `4.5:1` |
| **Ink L4 (Disabled / Decorative)** | Disabled controls, decorative dots | `|Lc| ~40–45` | Non-essential | **Forbidden** for any text the user needs to read |

### 4.3 Chromatic Ratio & Colored-Surface Tint Law
- **70–90% Neutral** (Canvas/Surface/Ink) · **5–10% Single Primary Accent** (CTA, active state, focus ring) · **0–5% Semantic Status** (always paired with non-color icon/shape).
- **Split Fill vs Text Tokens**: Bright brand fills (`brand.solid` for button bg) MUST have a darker high-contrast companion (`brand.text` `≥ 4.5:1` on white) for links and active labels.
- **No Raw Gray on Colored Surfaces**: Secondary text inside a tinted banner/chip must take the banner's own hue at darker lightness (e.g., deep blue `#1E3A8A` on `#EFF6FF`), never muddy neutral `#6B7280`.

---

## 5. Whole-Screen Harmony Audit (Mandatory After Every Local or Full Edit)

Run this **6-point full-screen check** (plus `verify_ui_render.py` on Web) before declaring ANY screen done:

1. **Edge-Rail Ruler Test**: Draw two imaginary vertical lines down the left and right edges at `--edge-x`. Do top bar, headings, cards, floating stacks, and bottom actions all kiss the EXACT same rails?
2. **Icon & Control Silhouette Test**: Do all icons in the same slot share one stroke weight, one size tier, and `45%–52%` optical fill inside uniform frames?
3. **Nesting Inequality Test**: Is `internal gap < card padding ≤ peer gap ≤ edge margin < zone gap` true across EVERY section?
4. **Heading Ownership Test**: Does every section heading have visibly more air above it than below it (`≥ 1.8:1`)?
5. **Text & Ink Separation Test**: Are there strictly `≤ 4` ink tiers (zero random mid-grays), `≥ 2` differentiating axes between adjacent text levels, and CJK body line-height `≥ 1.5`?
6. **Whole-Screen Weight Test**: Viewed at full screen (never cropped), does visual weight feel calm and evenly anchored with zero awkward wrapping mismatches across peer rows?
