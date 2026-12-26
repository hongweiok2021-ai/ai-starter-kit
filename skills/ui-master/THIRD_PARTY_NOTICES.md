# Third-Party Notices

`ui-master` v3.2 integrates curated, unmodified original-English playbooks, enterprise reference design systems, and distilled principles from the open-source projects below. All rights remain with their respective authors.

---

## 1. Vendored Verbatim Playbooks

### 1.1 `pbakaus/impeccable` (`v4.13.1`, commit `2c8eadf`)
- **Author**: Paul Bakaus
- **Source**: https://github.com/pbakaus/impeccable
- **License**: Apache License 2.0 (see local full copy [licenses/APACHE-2.0.txt](licenses/APACHE-2.0.txt))
- **Files included** (`references/impeccable/*.md`, 27 unmodified English files):
  - `craft-floor.md`, `operate.md`, `mode-operate.md`, `mode-persuade.md`, `mode-read.md`
  - `shape.md`, `document.md`, `extract.md`
  - `distill.md`, `quieter.md`, `bolder.md`, `typeset.md`, `layout.md`, `colorize.md`, `clarify.md`, `harden.md`, `adapt.md`, `optimize.md`, `onboard.md`
  - `polish.md`, `audit.md`, `critique.md`, `critique-rubric.md`
  - `ios.md`, `android.md`, `audit.native.md`, `adapt.native.md`
- **Local adaptation note** (in `SKILL.md` §2, upstream files untouched): CLI launcher calls (`scripts/impeccable ...`) are mapped to local `scripts/check_ui_craft.py`, direct `read_file`, and browser screenshots; `animate.md` is intentionally excluded so motion ownership stays single-source under `references/emil/`.

### 1.2 `emilkowalski/skills` (commit `f2a50de`)
- **Copyright**: Copyright (c) 2026 Emil Kowalski
- **Source**: https://github.com/emilkowalski/skills
- **License**: MIT License (full text reproduced below)
- **Files included** (`references/emil/*`, verbatim English; `SKILL.md` renamed to `playbook.md` solely to prevent duplicate recursive skill discovery):
  - `ui-cheatsheet.md`, `performance-cheatsheet.md`
  - `emil-design-eng/playbook.md`, `apple-design/playbook.md`
  - `animate/{playbook.md, RECIPES.md}`, `choreograph/{playbook.md, RECIPES.md}`, `review-animations/{playbook.md, STANDARDS.md}`, `improve-animations/{playbook.md, AUDIT.md, PLAN-TEMPLATE.md}`
  - `remove-animations/playbook.md`, `animation-performance/playbook.md`, `gestures/playbook.md`, `animation-vocabulary/playbook.md`, `find-animation-opportunities/playbook.md`
  - `fix-layout-shift/{playbook.md, CATALOG.md}`, `mobile-native/playbook.md`, `pick-ui-library/playbook.md`, `prototype/{playbook.md, PICKER.md}`
  - `break-ui/{playbook.md, CATALOG.md}`, `learn-taste/playbook.md`

### 1.3 `google-gemini/demolab` — `gemini-frontend-design` (`v1.0.0`)
- **Author**: Google Gemini DemoLab
- **Source**: https://github.com/google-gemini/demolab
- **License**: Apache License 2.0 (see [licenses/APACHE-2.0.txt](licenses/APACHE-2.0.txt))
- **Files included**: `references/web-layout-craft.md` (with workspace header & project design guide precedence note prepended).

### 1.4 `nextlevelbuilder/ui-ux-pro-max-skill` (commit `10c9400`)
- **Copyright**: Copyright (c) 2024 Next Level Builder
- **Source**: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **License**: MIT License (full text reproduced below)
- **Files included**: `references/app-pre-delivery.md` (verbatim `pro-rules.md`) and `references/quick-reference.md` (verbatim UX priority rule lookup referenced by `pro-rules.md`).
- **Distilled concepts** (in `references/design-dials-and-gates.md`): 3 Design Dials (`variance`, `motion`, `density`), 10-tier UX Priority Order, Master + Page Override pattern. (Static 3.1MB CSV recipe catalog intentionally omitted.)

### 1.5 `nexu-io/open-design` (`v0.27.4`, commit `de4359c`)
- **Source**: https://github.com/nexu-io/open-design
- **License**: Apache License 2.0 (see [licenses/APACHE-2.0.txt](licenses/APACHE-2.0.txt))
- **Files included**:
  - `references/foundations/{laws-of-ux.md, state-coverage.md, form-validation.md, rtl-and-bidi.md}` (verbatim English craft micro-books)
  - `references/brands/{github.md, ibm-carbon.md, raycast.md, figma.md}` (from `design-systems/*/DESIGN.md` with 2-line workspace precedence header prepended)

---

## 2. Distilled Principles (No Upstream Files Vendored)

### 2.1 `Trystan-SA/product-engineer-skills` (`tag: v1-design-prompt`, commit `3c3ddb0`)
- **Copyright**: Copyright (c) 2026 Trystan Sarrade
- **Source**: https://github.com/Trystan-SA/product-engineer-skills
- **License**: MIT License
- **Distilled concepts** (in `references/design-dials-and-gates.md`): Conditions instead of quotas; the five-question filler test; optional hidden live-tweak panel (`make-tweakable`).

### 2.2 `openartifactsai/open-artifacts` (formerly `JimLiu/baoyu-design` / `open-artifact`, commit `b26f62d`)
- **Copyright**: Copyright 2026 Jim Liu 宝玉
- **Source**: https://github.com/openartifactsai/open-artifacts
- **License**: Apache License 2.0 (see [licenses/APACHE-2.0.txt](licenses/APACHE-2.0.txt))
- **Distilled concepts** (in `references/design-dials-and-gates.md`): Stable option identity across turns; honest tradeoff disclosure per option; semantic HTML & `flex`/`grid` + `gap` in mockups.

---

## 3. MIT License Text (Applies to 1.2, 1.4, and 2.1 Above)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
