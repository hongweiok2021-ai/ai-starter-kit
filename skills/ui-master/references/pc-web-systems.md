# PC Web Systems Craft Playbook (`Operate` Mode)

> **Precedence**: Rank 4 domain playbook for **desktop / PC web applications, SaaS tools, spatial GIS/map workbenches, enterprise ops consoles, and back-office admin panels**.
> Yield to Rank 1 (user prompt), Rank 2 (project or PC-specific design guidelines, if any), and Rank 3 (`references/taste-profile.md`).
> **Pairs with**: [spatial-and-type-grammar.md](spatial-and-type-grammar.md), [impeccable/craft-floor.md](impeccable/craft-floor.md), [impeccable/operate.md](impeccable/operate.md), [foundations/state-coverage.md](foundations/state-coverage.md), [foundations/form-validation.md](foundations/form-validation.md), [emil/break-ui/playbook.md](emil/break-ui/playbook.md).

---

## 1. The Core Truth of World-Class PC Software

Great PC web apps (Linear, Apple Maps/Finder, Adobe Spectrum S2, GitHub Primer, Figma, Raycast, Stripe Dashboard) feel like **calibrated instruments**, not marketing websites stretched across a monitor.

- **Chrome recedes; user work dominates.** Neutral surfaces (`70–90%` of pixels) turn the workspace into a quiet gallery wall where maps, plots, tables, status flags, and active selections carry the color.
- **Native desktop discipline.** Keep standard OS scrollbars (no thin decorative scrollbars that vanish when dragging); support keyboard navigation, text selection inside data cells, right-click/middle-click affordances where expected, and predictable Escape-to-dismiss stacking.
- **Zero visual noise.** Default to **no `backdrop-filter: blur` frosted glass**, no specular rim glow, no noise grain overlays, no gradient text, no one-sided accent bars on rounded cards.

---

## 2. Five PC Web System Archetypes & Exact Anatomy

Pick the archetype that matches the primary user task on the current screen:

### 2.1 Full-Bleed Spatial / Map / Canvas Workspace (e.g., GIS / Farmland Management)
- **Hero Allocation**: The map or interactive canvas owns `100%` of the viewport (`height: 100dvh; overflow: hidden`) — never bury a map inside a tiny boxed card when spatial inspection is the main job.
- **Floating HUD Translucency (Pre-iOS-7 Style)**: Controls hovering directly over satellite imagery or busy canvas may use **tinted solid-color translucency (`75–85%` opaque, ZERO `backdrop-filter: blur`)** — e.g., light HUD `rgba(255, 255, 255, 0.84)` or dark HUD `rgba(18, 27, 21, 0.80)` with a crisp `1px` hairline stroke and guaranteed `≥4.5:1` foreground text contrast. Non-map docked panels stay fully opaque.
- **No Redundant View Switchers**: Pick **one** clear layout switch (e.g., `地图 | 分栏 | 列表`) in **one** predictable anchor — never duplicate view pills across both top bar and drawer header.
- **Slide-Over List / Inspector Drawer**:
  - Width: `360px` (compact list) or `420px` (list + filter + rich metadata), collapsible via toggle + shortcut (`[`), maintaining `≥60%` unobstructed map at `1440px`.
  - Keep a **quiet header**: title + count (`tabular-nums`) + close/collapse + search. Never cram decorative sparklines or marketing slogans above the list.
- **Theme-Invariant Map Layer**: Plot edges (`#FFFFFF`), selected highlight (`#FFD54F`), and over-imagery dark pills (`overlay_pill_dark` + `#FFFFFF`) stay invariant when switching UI themes.
- **Bottom-Corner Telemetry Strip**: Scale bar (integer `米`), cursor coordinates / zoom level, and active layer toggle tucked low-contrast along the bottom edge in `tabular-nums`, never floating near primary work areas.

### 2.2 Enterprise App Frame & Ops Console (Admin / Back-Office)
- **Fluid vs Constrained Width**:
  - Multi-column ops dashboards & dense consoles: **fluid full-width** (no restrictive `max-width: 1200px` wasting 40% of a `1920px` monitor).
  - Settings, prose documentation, and narrow single-entity forms: cap content width (`680–840px` for forms, `65–75ch` for prose) aligned cleanly left inside the workspace (not stranded tiny in the middle of a giant gray screen).
- **Navigation Shell**:
  - Left primary rail: `220px` expanded / `56px` collapsed icon-only (with instant tooltips after the first hover). Maximum `5–8` top-level items grouped into `≤3` quiet sections (Miller/Cowan working-memory bound).
  - Top bar: `48–52px` high, carrying page title / breadcrumb on left, global search (`⌘K`) in middle/right, and **at most 1 primary CTA** + account menu on far right. Background integrates cleanly with L0 canvas + `1px` hairline bottom border. **Zero duplicate controls**: never stack two text search inputs (`topbar search` + `table search`) or duplicate status dropdowns (`topbar status select` + `table status pills`) on the same screen; use ONE `⌘K` compact button (`⌘K`) if the table already has an inline filter search, and keep toggle labels identical between chart and table.
- **Top KPI Band (If Earned)**:
  - Maximum `3–5` decision-driving numbers in one horizontal band (`L1` flat strip separated by `1px` vertical hairlines, OR uniform `L2` cards — never nested cards!).
  - Every KPI shows: **short plain label**, **big `tabular-nums` value** (e.g., `12,480.5 亩`), and **meaningful comparison** (delta + exact period, e.g., `较昨日 +3.2%`).
  - **Ban fake/decorative sparklines**: Only include a trend sparkline if it reveals actionable movement across real data AND resists extreme outliers (otherwise show the clean number alone).

### 2.3 High-Density Data Tables & Batch Workflows
Tables are the backbone of PC web systems. Follow every rule below:

| Property | Standard | Never Do |
| --- | --- | --- |
| **Row height** | `36px` (ultra-dense) / `40px` (standard ops) / `48px` (2-line with avatar/subtitle) | Arbitrary mixed heights unless wrapping intentional notes |
| **Numeric columns** | **Right-aligned**, `font-variant-numeric: tabular-nums`, identical decimal precision per column (`亩` 1 decimal, `米` integer) | Left-aligning numbers or stripping trailing `.0` (`82` next to `82.5`) |
| **Text columns** | Left-aligned, `min-width: 0` inside flex/grid; header aligned identically to cell data | Center-aligning multi-word table prose |
| **Truncation policy** | **2-line clamp (`-webkit-line-clamp: 2`)** for long primary titles/fault names so critical identifiers stay readable (`title` tooltip for overflow); **middle-ellipsis** for filenames/IDs/hashes; **NEVER truncate** numbers, money, area, dates, phone tails (never `尾号 9...`), or primary statuses | 1-line ellipsis hiding fault names on `1280×720`, or truncating `30,572,286.8 亩` into `30,572…` |
| **Status badges (a11y)** | **Non-color triple-encoding**: pair a **distinct geometric/semantic SVG icon** (`▲` urgent/danger, `⟳`/`●` active, `◷` pending/review, `✓` done) + text + `1px` tinted stroke consistently across table, filter pills, and legends | Using identical solid dots `●` for every status (color-only cue fails colorblind users) |
| **Sticky mechanics** | Sticky `thead` during vertical scroll; sticky left identifier & optional right action column when horizontally scrollable (with subtle edge shadow only while scrolled) | `overflow-x: hidden` on ancestors breaking `position: sticky` (use `overflow-x: clip`) |
| **Filter bar** | Sits directly on `L1` canvas above the table (`gap: 8px`), inline search + `2–4` high-frequency filter pills + `更多筛选` popover + clear-all link when filters active | Wrapping the filter bar inside its own white card on top of a white table card |
| **Row selection & bulk ops** | Checkbox column → when `selected > 0`, reveal a crisp contextual action bar (count + `批量导出` / `修改分组` / `删除` + `取消选择`) without shifting page layout | Rendering 6 disabled bulk buttons permanently cluttering the toolbar |
| **Large volume** | Paginate with explicit total (`共 1,284 条 · 第 1/26 页`) OR virtualize rows above `~200–500` items. When `totalPages === 1`, display the clean record count (`共 8 条`) and **omit redundant disabled `上一页 / 下一页` buttons** | Dumping 5,000 live DOM `<tr>` nodes freezing scroll, or printing dim disabled prev/next buttons on a 1-page list |
| **Row hover & actions** | Subtle surface tint (`surface.subtle`, `≤120ms` color-only — zero row `scale` or lift!). Always keep primary click or `•••` menu reachable via keyboard & focus-within | Making row actions visible *only* on mouse hover with no keyboard focus reveal |

### 2.4 Master-Detail Inspector & PC Forms
- **Prefer Inline / Split / Right Drawer over Modals**: Keep users inside their list context when viewing or editing a single record (`400–480px` slide-over drawer with `Esc` to close). Reserve centered `<dialog>` modals strictly for **destructive confirmations** (`status.danger`) or **interrupted single-step flows** that require focus lock.
- **Form Structure**:
  - Top-aligned visible `<label>` directly over control (`6px` label-to-input gap, `16–20px` field-to-field gap, `28–32px` section-to-section gap — clear 2:1 proximity hierarchy).
  - Never use `placeholder` as the only label.
  - Pair fields horizontally **only** when they form one natural concept (`开始日期` + `结束日期`, `省 / 市 / 区`, `最小亩数` + `最大亩数`).
  - Long edit forms pin a **sticky bottom bar** showing unsaved state + `取消` (secondary) + `保存` (primary).
  - Validation lifecycle follows [foundations/form-validation.md](foundations/form-validation.md): validate on **first blur**, re-validate on **input** while invalid, preserve all user inputs on server error.

### 2.5 Keyboard-First Command Palette & Shortcuts (`⌘K` / `Ctrl+K`)
- **0ms open / close**: Zero animation on keyboard-invoked command palette (`emil/remove-animations`).
- Supports `↑` / `↓` wrap-around navigation, `Enter` execute, `Esc` close **and restore focus** to the previously focused element.
- Group results cleanly (`页面跳转`, `地块/数据`, `快捷操作`) with right-aligned keycap hints (`<kbd>`).

---

## 3. Desktop Viewport & Scaling Matrix

Test every PC web system at **all four** widths (plus `200%` browser zoom sanity check):

| Viewport | Typical Device | Mandatory Verification |
| --- | --- | --- |
| **`1280×720`** | 13" office / field laptop (at 125–150% OS scale) | Zero horizontal page scroll; sidebar can collapse cleanly; primary table/map + CTA remain usable without overlapping chrome |
| **`1440×900`** | Standard MacBook / design baseline | Primary target balance; drawer leaves `≥60%` of map/canvas visible; top KPI strip stays single-row |
| **`1920×1080`** | Standard 24" desktop monitor | Tables & maps use fluid width productively; prose/settings cap at readable width (`65–75ch` / `840px`) |
| **`2560×1440`** | 27" QHD / ultrawide monitor | No awkward 2,000px-wide form inputs or left/right label-value gaps across opposite screen edges |

> Never use `width: 100vw` (includes Windows classic scrollbar width → horizontal overflow). Use `width: 100%` + `overflow-x: clip`.
> For fluid card/stat grids, use `grid-template-columns: repeat(auto-fit, minmax(min(<min>px, 100%), 1fr))` so narrow panes collapse to 1 column without overflowing. Always declare `[hidden] { display: none !important; }` whenever combining HTML `hidden` with `display: flex/grid`.
> When recreating or refining an **existing** UI whose source repo is accessible, read the real CSS/tokens/components directly and copy exact numeric values — never approximate from memory or screenshot guesses.

---

## 4. Two-Track Spacing & Elevation System (Adobe Spectrum S2 Inspired)

- **Track 1 — Component Internal Spacing** (tight, holds objects together): `4px` (icon-badge), `6px` (label-input), `8px` (icon-text, chip gap, inline controls), `12px` (compact card/cell padding), `16px` (standard card/drawer padding).
- **Track 2 — Layout Regional Spacing** (generous, separates distinct ideas): `20px`, `24px`, `32px`, `48px` (geometric progression — perceptually distinct steps).
- **Flat 4-Layer Surface Ladder (Zero Shadow Pile-Up)**:
  - `L0` Canvas / shell frame (`surface.canvas`, shadow `none`).
  - `L1` Direct-on-canvas bars: breadcrumbs, filters, KPI hairlines (transparent, optional `1px` `surface.divider`).
  - `L2` Primary content containers: cards, tables, docked drawers (`surface.card`, `1px` `surface.card_stroke`, light shadow `0 1.5px 4px rgba(0,0,0,0.04)` / dark shadow `none`).
  - `L3` Transient floating layers: popovers, dropdowns, dialogs, toasts (`surface.card`, elevated border + soft downward offset shadow; use `<dialog>`, Popover API, `position: fixed`, or portal so parent `overflow: hidden/auto` never clips menus!).

---

## 5. Extreme Data & Performance Resilience (`PC`)

1. **Outlier Protection & Chart Honesty**: Real production datasets always include corrupted/test spikes (e.g., `30,572,286.8 亩` among `45.2 亩` fields or `9,842,310.5 元` test work orders). When `max > 10 × P95`, apply a **broken linear axis** (preferred for 1–2 extreme spikes) or **log₁₀ scale**:
   - Broken-axis outlier bars get a **45° diagonal hatch pattern** (non-color distinction) + explicit break ticks (`//`) + multiplier chip (e.g., `664×`); verify normal-axis bars align pixel-accurately to the stated cap dashed line.
   - Log₁₀ axes **ALWAYS start at `1` (NEVER `0`!)** with localized power-of-10 ticks extending strictly above `max` (`1 / 10 / 100 / 1千 / 1万 / 10万`).
   - Keep **currency & unit formatting identical** across KPI, chart, and table (never mix `¥` in charts with `元` in tables; never mix `km` with integer `米`).
2. **All 5 States Mandatory**: Every data region implements `Populated`, `Loading` (respecting `0–300ms` zero-flash threshold in `state-coverage.md`), `Empty` (first-use vs no-results echo with `重置筛选`), `Error` (what happened + why + retry button preserving filters/inputs), and `Edge` (`0` / `1` / `1,000+` rows, ultra-long Chinese/English strings, missing optional fields omitting orphan `—`).
3. **Performance Frugality**: No `transition: all`, no animating `width`/`height`/`top`/`left`/`box-shadow`/`filter: blur`, no idle `animate-pulse` on non-loading icons, no unnecessary CSS variable mutations on high-level parents during drag/resize.

---

## 6. Binary Pre-Ship PC Gate

- [ ] At `1280×720` and `1440×900`, zero horizontal overflow, zero clipped buttons/dropdowns, zero redundant view switchers.
- [ ] All numeric columns/KPIs right-aligned with `tabular-nums`, unified currency/units (`亩` 1 decimal, `米` integer), and zero duplicate search/status controls.
- [ ] Status badges use distinct non-color geometric/semantic icons (`▲`/`⟳`/`◷`/`✓`) consistently across table and filters; single-page tables omit disabled `上一页/下一页`.
- [ ] Zero card-inside-card nesting; filter bar sits on `L1`; `≤3` large solid `brand.solid` fills visible per screen.
- [ ] Zero `backdrop-filter: blur` by default (map HUD uses zero-blur `75–85%` tinted translucency with `≥4.5:1` text contrast).
- [ ] Native scrollbars preserved; visible `:focus-visible` ring (`≥3:1` contrast) on every interactive control; `⌘K` / keyboard nav responds at `0ms`.
- [ ] Survives `break-ui` toggle (`Demo` / `Worst case` with extreme outlier + long text + missing fields / `Empty` / `One` / `1,000+` strategy).
- [ ] Passes `python3 "<ui-master>/scripts/check_ui_craft.py" <path>` (and `--strict` review for new builds) + verified via real browser screenshot.
