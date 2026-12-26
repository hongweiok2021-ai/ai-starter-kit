# Design System Benchmark: Adobe Spectrum 2 (S2 / React Spectrum)

> Category: Enterprise Pro Tool & Cross-Platform App System (PC Web · Desktop · Mobile)
> Grounded in official Adobe Spectrum 2 & `@react-spectrum/s2` public design system specifications.
> Workspace Rule: Study structure, token layering, two-track spacing, density scaling, and neutral separation — NEVER copy brand logos or clone an empty shell without real product content. Where present, the Rank 2 project design guide overrides palette hexes.

---

## 1. Why Spectrum 2 Produces Instant "High-End" Prototypes

When teams hand Spectrum 2 / React Spectrum to an AI agent, output quality jumps overnight — **not** because of fancy gradients or blur effects, but because **thousands of micro-decisions are already mathematically locked**:
- Perceptually uniform gray steps (engineered via Adobe Leonardo) eliminate muddy, flat enterprise screens.
- Explicit semantic state tokens (`-default`, `-hover`, `-down`, `-selected`, `-focus`, `-disabled`) prevent half-finished controls.
- Dual-scale density (`desktop` pointer precision vs `mobile` touch ergonomics) uses the same component vocabulary without breaking hit targets.
- A predictable **App Frame** anchors navigation, header, workspace, and inspector drawers so users never guess where controls live.

### Four Core Principles
1. **Rational**: Driven by real workflows, data density, and rendering performance — never arbitrary decoration.
2. **Human**: Accessible by default (WCAG + keyboard + screen-reader semantics via React Aria), approachable without losing precision.
3. **Focused**: Delivers what is needed when needed; chrome recedes so the user's canvas/document/data leads.
4. **Collaborative**: Shared token vocabulary across design and engineering (`global → semantic → component`).

---

## 2. Three-Tier Token Architecture

1. **Global (Primitive) Tokens**: Context-free ramps (`gray-25`..`gray-1000`, `spacing-100`..`spacing-800`).
2. **Semantic Tokens (Primary API for all UI code)**: Map intent + state (`background-base`, `background-layer-1`, `background-layer-2`, `accent-background-color-default`, `accent-content-color-default`, `neutral-subdued`).
3. **Component Tokens (Use Sparingly)**: Strictly local values (`tooltip-maximum-width`, `table-row-height-compact`).

### Verified Adaptive Neutral Gray Ladder (`gray-25` → `gray-100`)

Low-end grays adapt automatically between light and dark themes to separate nested structural layers **without heavy drop shadows**:

| Token | Light Mode | Dark Mode | Structural Role |
| --- | --- | --- | --- |
| `gray-25` | `#FFFFFF` | `#111111` | Cleanest elevated layer / active editor canvas / primary card |
| `gray-50` | `#F8F8F8` | `#1B1B1B` | Base app shell / quiet sidebar / secondary grouping container |
| `gray-75` | `#F3F3F3` | `#222222` | Subtle surface tint / recessed track / alternating row fill |
| `gray-100` | `#E9E9E9` | `#2C2C2C` | Default structural borders, hairlines, calm control hover fills |
| `gray-700–1000` | Deep charcoals | High-legibility off-whites | Secondary labels (`gray-700`), primary body & icons (`gray-800–900`) |

> **Key Lesson**: Notice the tight, intentional luminance step between `#FFFFFF` → `#F8F8F8` → `#F3F3F3` → `#E9E9E9` (light) and `#111111` → `#1B1B1B` → `#222222` → `#2C2C2C` (dark). No pure `#000000` void, no harsh `#CCCCCC` wireframes!

---

## 3. Two-Track Geometric Spacing & Density

Linear spacing (`4, 8, 12, 16, ..., 72, 80`) breaks down at extremes because humans cannot perceive `72px` vs `80px`. Spectrum 2 splits spacing into two tracks using a **geometric progression** rounded to familiar pixels:

- **Track 1 — Component Spacing** (internal cohesion): `2px`, `4px`, `8px`, `12px`, `16px`. Governs icon-to-label gap, button horizontal padding, cell insets.
- **Track 2 — Layout Spacing** (structural independence): `16px`, `24px`, `32px`, `48px`, `64px`. Governs gaps between toolbars, panels, cards, and major sections.
- **Scalable Density Modes**:
  - **Compact / Pro Desktop**: Denser row heights (`32–36px`), tighter internal padding (`6–8px 12px`), `13–14px` body for timelines, tables, GIS panels, and asset grids.
  - **Standard Desktop**: `40px` table rows, `36–40px` toolbar controls, `14px` body.
  - **Touch / Mobile**: Scales padding, heights, and hit targets (`≥44dp/pt`) together without dropping the visual hierarchy.

---

## 4. App Frame & Component Anatomy for PC Web Systems

- **App Frame**: Standard shell composed of `[Left Collapsible Rail] + [Slim Top Workspace Bar] + [Primary Canvas / Table] + [Optional Right Inspector Panel]`.
- **Action Discipline**: One prominent accent CTA (`variant="accent"`) per primary context; routine toolbar actions use quiet neutral/secondary styling (`isQuiet` ghost or subtle hairline).
- **Accessible Primitives**: When building real React web systems, prefer `@react-spectrum/s2` or unstyled `react-aria-components` (or Base UI / Radix) over hand-rolled `<div>` dropdowns, comboboxes, tables, and dialogs.
- **Zero Chrome Noise**: Spectrum 2 relies on crisp rounded rectangles, hairline separation, clear typography weight/size contrast, and explicit focus rings — never frosted blur glass or glowing neon rims.

---

## 5. Empty-Frame Warning (How AI Ruins Spectrum)

- **Bad**: Dumping neutral gray boxes with `#FFFFFF` inside `#F8F8F8` and zero typographic contrast, zero status pills, zero realistic rows, and zero `:hover`/`:active`/`:focus-visible` states.
- **Good**: Pair the quiet `gray-25/50/75/100` shell with **high-signal content**: crisp `tabular-nums` figures, clear semantic status pills (with non-color icons), real row density, active selected states, and instant keyboard workflows.
