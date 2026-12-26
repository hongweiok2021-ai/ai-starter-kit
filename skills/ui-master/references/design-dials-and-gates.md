# Design Dials, Principles & Pre-Flight Gates

Compact synthesis of non-overlapping principles distilled from:
- `Trystan-SA/product-engineer-skills` (`v1-design-prompt`, MIT)
- `nextlevelbuilder/ui-ux-pro-max-skill` (MIT)
- `openartifactsai/open-artifacts` (Apache-2.0)

Load this file during **Stage 1 (planning / scoping)** or when translating vague tuning feedback ("紧凑一点 / 少点动效 / 稳一点").

---

## 1. Conditions Instead of Quotas (`cdsp-v1`)

Never invent numeric quotas ("ask 3 questions", "add at least 2 micro-interactions", "include 4 visual ingredients"). Frontier models treat quotas as literal contracts and cram filler to hit the number.

- **Questions**: Ask only questions whose answers genuinely change what you build. If a minor choice is reversible, make a sensible default, proceed, and state the assumption in 1 line.
- **Visual elements & motion**: Add only when a specific task condition calls for it. Empty space is breathing room, not a defect to pad with sparklines or eyebrow labels.

## 2. The Five-Question Filler Test (`cdsp-v1`)

Before keeping any non-data text, badge, chart, divider, or card, ask:
1. Does it answer a question the user actually has? (`No` → remove)
2. Does it advance the user's task or narrative? (`No` → remove)
3. Could the user understand and finish the page without it? (`Yes` → remove)
4. Is there a clearer, shorter way to say it? (`Yes` → shorten)
5. Does it serve the user, or does it serve the designer's itch to fill space? (`Designer` → remove)

> When the project has a banned filler copy list or a checker for filler copy, apply them as hard gates.

## 3. Three Design Dials (1–10 Tuning Knobs, adapted from `ui-ux-pro-max`)

When the user adjusts a screen ("再紧凑点 / 太跳了 / 动画少点"), dial explicitly instead of guessing wildly:

| Dial | Low (`1–3`) | Mid (`4–7`) | High (`8–10`) | Default for Operate Tools |
| --- | --- | --- | --- | --- |
| `variance` | Symmetrical, calm, familiar grids | Balanced, restrained hierarchy | Bold, asymmetric, expressive (`Persuade` only) | `2–4` |
| `motion` | Instant / minimal state feedback (`≤150ms`) | Purposeful transitions on modals/drawers | Authored hero choreography (`Persuade` only) | `2–3` |
| `density` | Spacious (`24–64px` rhythm, landing/read) | Standard (`12–24px` rhythm) | Dense workspace / data table (`4–16px` rhythm) | `6–8` |

- **Auto rule**: Whenever `density >= 7` or the surface is an internal/admin/operations tool, pick a structured app-shell layout and exclude blur-heavy decoration.

## 4. UX Priority Order (`1 → 10`, adapted from `ui-ux-pro-max`)

When fixing multiple issues, spend effort top-down instead of polishing tiny cosmetics while broken fundamentals remain:

1. **Accessibility** (contrast ≥ 4.5:1 body / 3:1 large & icons, keyboard focus visible, labels on icon buttons)
2. **Touch & Interaction** (`≥44px` iOS / `≥48dp` Android targets, clear pressed feedback, no hover-only traps)
3. **Performance** (no layout thrash, reserve media space / CLS < 0.1, lightweight surfaces)
4. **Surface & Icon Discipline** (consistent vector icons, zero emoji as UI icons, honest materials)
5. **Layout & Responsive** (no horizontal scroll, structural reflow, no `100vw` traps)
6. **Typography & Semantic Color** (semantic tokens, zero raw hardcoded hex in components, `tabular-nums`)
7. **Motion** (purposeful, fast, interruptible, `prefers-reduced-motion`, delete high-frequency motion)
8. **Forms & Feedback** (visible labels, inline field errors, empty/loading/error states)
9. **Navigation** (predictable back, clear current location, bottom nav ≤ 5)
10. **Charts & Data** (only when readable under extreme real-world outliers; hand off to `dataviz`)

## 5. Multi-Option Exploration Discipline (`open-artifacts`)

When offering 2–4 direction options (delegated to `huashu-design` for full 3-direction visual exploration):
- **Genuine axes**: Each option must differ on a real structural/aesthetic axis you can name — never 3 minor tint shifts of one layout.
- **Stable option identity**: Once labeled `Option A` / `Option B` / `Option C`, never rename or renumber them across turns.
- **Honest tradeoffs**: Give every option its real motivation AND its main downside in plain text — never rig the vote toward one favorite.
- **Semantic HTML even in mockups**: Use real `<button>`, `<a href>`, `<input>` + `<label>`, and `flex`/`grid` + `gap` instead of clickable `<div>` soup.

## 6. Master + Page Override Pattern (`ui-ux-pro-max`)

For multi-page apps, keep one system-wide constitution (`DESIGN.md` / `MASTER.md`) and record per-page exceptions in a thin override note (`pages/<page>.md`) rather than duplicating or drifting global tokens.

## 7. Live In-Browser Tweaks Panel (Optional, adapted from `cdsp-v1/make-tweakable`)

When the user wants to compare fine-grained adjustments ("再松一点 / 圆角小一点 / 透明度调一下") without waiting for multiple regeneration turns, add **one** compact floating panel (`3–6` meaningful CSS-variable controls: e.g., density, theme, radius scale, HUD alpha `75%–85%`, type scale) inside a standalone prototype:
- **Hidden by default** (triggered via `?tweak=1` URL param or a quiet shortcut like `T`). When off, **100% invisible** — zero floating edit chrome polluting clean screenshots.
- Bind controls directly to `:root` custom properties (`document.documentElement.style.setProperty(...)`) and persist state in `localStorage` or URL params so reloads retain choices.
- Never ship edit-mode tweak panels into production code.
