# Mobile App Craft Playbook (Android · iOS · H5/PWA)

> **Precedence**: Rank 4 domain playbook for **native mobile Apps (Android XML/Compose, iOS SwiftUI/UIKit, React Native, Flutter) and mobile web / H5 / mini-program-like web apps**.
> **CRITICAL**: **Rank 2 project design rules ALWAYS override** the generic Material/HIG defaults below for touch targets, feedback, theme tokens, contrast, titles and units.
> **Pairs with**: [spatial-and-type-grammar.md](spatial-and-type-grammar.md), [app-pre-delivery.md](app-pre-delivery.md), [emil/gestures/playbook.md](emil/gestures/playbook.md), [emil/mobile-native/playbook.md](emil/mobile-native/playbook.md) (for H5/PWA), [impeccable/android.md](impeccable/android.md) or [impeccable/ios.md](impeccable/ios.md).

---

## 1. Ergonomics & One-Handed Thumb Geometry

People use mobile apps while walking, riding a tractor, standing in bright sunlight, or holding equipment in the other hand.

- **Thumb Zone Allocation** (`390×844` / `360×800` baseline):
  - **Bottom 40% (natural thumb arc)**: Primary navigation bar (`≤5` items, icon + 1–2 word label, no wrapping), primary CTA (`48dp` full-pill if specified by the project), map action floating triggers, bottom sheet drag area.
  - **Middle 40% (easy viewing + scroll)**: Content feed, cards, list rows, active map canvas.
  - **Top 20% (hard to reach)**: `44dp/pt` top bar (+ system status-bar safe area) reserved for **back navigation, concise centered title, and infrequent secondary actions** — never trap a primary workflow button only at top-right!
- **Hit Target Floor**:
  - Projects with explicit target sizes: **follow the project minimum** (e.g., `≥44×44dp`); expand small `30dp` visual filter pills via invisible touch padding so layout stays crisp without cramped tapping.
  - Standalone apps without project overrides: `≥44×44pt` (iOS) / `≥48×48dp` (Android Material), `≥8dp` gap between adjacent touch targets to prevent fat-finger misfires.
- **No Hover Dependency**: Touch has no hover state. Every interactive element must look tappable **at rest** (shape, tint, chevron, or border). In H5/PWA, gate every `:hover` rule inside `@media (hover: hover) and (pointer: fine)` and set `-webkit-tap-highlight-color: transparent` with an explicit `:active` state.

---

## 1.5 Concept-Level App Paradigms (Optional Lenses, NOT Quotas)

Before defaulting every new App screen to "top bar + card list + 5 tabs", ask one question (inspired by `huashu-design/references/app-paradigms.md`, derived from Apple App Store Awards finalists): **What does this task actually look like in the physical world?** Borrow at most **1 structural mechanism** — never copy another App's colors/brand skin:

| Lens | Core Question | Best Fit / Caution |
| --- | --- | --- |
| **Signature Object** | What is the 1 control users touch every day — can we craft it to 120% while keeping everything else plain? | Avoid repeating custom widgets on every screen |
| **Content as Canvas** | Strip all chrome — does the map / photo / record stand on its own? Build back only what is essential | Maps, cameras, galleries; skip for pure settings |
| **Shape Over Flat List** | Does time, route, progress, or severity have a natural shape (timeline, arc, bar, field polygon)? | Use tables/lists when exact number reconciliation matters |
| **Human Judgment First** | Beside every raw number, does the user instantly know *good vs warning* and *what to do next*? | Pair status badge (`正常/偏高/紧急`) + action; skip noise |
| **AI Lives on the Object** | Can smart detection/autofill land directly inside the field or card instead of a giant chatbot screen? | Avoid sparkles/purple-glow fake-AI chrome |
| **Design for the Hardest Moment** | What does one hand + bright sunlight + shaky tractor / poor eyesight force this screen to look like? | Always valid — yields clear hierarchy & big hitboxes |

---

## 2. Outdoor & Field Sunlight Legibility

Agricultural and field apps live outdoors under direct sunlight with glare, dust, and wet fingers — not inside dim studio offices:

1. **Light Low-Glare Canvas Default**: Prefer bright, crisp tinted neutrals (`#F3F4F1` / `#F1F4F2` / warm paper `#F5F3EE` canvas + `#FFFFFF` cards) over dark reflective hero banners or dark-gray low-contrast UI; dark themes stay opt-in for night work (`night-field`). Avoid giant dark-filled KPI cards covering >25% of a daylight screen.
2. **Real Contrast Margin & Outdoor Type Floor**:
   - Body, secondary, and muted labels must clear **both** WCAG `≥4.5:1` and APCA `|Lc| ≥ 60`. Pale `#999999` text vanishes completely outdoors.
   - In direct-sunlight fieldwork apps (`巡田/测亩/外业`), keep **readable card notes, distances, and metadata `≥13px`** (never dim `12px` low-contrast grey washes for primary field notes; reserve `11–12px` strictly for compact chart ticks or native XML rows fixed at `12sp` by the project).
   - Give filter pills and status badges an explicit **`1px` tinted border** (`border: 1px solid ...`) — faint borderless gray/pastel washes bleach out under noon sun.
   - **Non-Color Status Triple-Encoding**: Every status badge & legend (`紧急`/`待复查`/`正常`, etc.) MUST pair a **distinct geometric or semantic icon** (`▲` urgent/danger, `◷` or `◎` review/warning, `●` active, `✓` normal/ok) + crisp label + high-contrast color/stroke, kept **100% identical** across list cards, filter bar, AND statistics tab (NEVER uniform color-only dots `•` or squares `■`!).
   - **One-Tap Labelled `☀ 强光` Toggle**: For standalone outdoor fieldwork/inspection apps (except screens whose top-bar budget is fixed by project rules), offer a **labelled `☀ 强光` contrast button** in the top bar (always include text `强光` beside the sun icon so users never confuse it with dark-mode toggle!) that boosts borders to `1.5px`, primary ink to `#0E1410`, and muted text to `≥7:1` — keeping full multi-skin theme pickers inside Settings (§4.1).
3. **Honest Over-Map HUDs (No Frosted Blur)**:
   - Over satellite maps, frosted `backdrop-filter: blur` turns into low-contrast visual mush and drains mobile battery/GPU.
   - Use **solid high-contrast floating controls** (`surface.card` + subtle shadow) OR **pre-iOS-7 tinted dark/light HUD pills** (`75–85%` opaque for standalone map controls, e.g., `rgba(18, 27, 21, 0.80)`, zero blur); for photo/thumbnail corner badges using a project-specific dark overlay token, use the prescribed value, e.g. `overlay_pill_dark` (`#A8121B15` Android ≈ `66%` alpha, Web `rgba(18, 27, 21, 0.66)`) + `#FFFFFF` bold `tabular-nums`.
   - Keep `theme_invariant` map strokes (`#FFFFFF` plot edge, `#FFD54F` selected glow) untouched across skin changes.
4. **Thumbnail Corner Discipline** (`D1` & `D2`):
   - Concentric radii (`14dp` card = `10dp` thumb + `4dp` inset) — never sharp corners or half-rounded "top-round bottom-flat" cuts inside padded cards.
   - `0.5dp` inner hairline stroke (`thumb_inner_stroke`) stops white sky/snow photos from bleeding into white cards.
   - Bottom `42%` gradient scrim behind over-photo area badges so white text stays readable over sunlit soil or bright crops.

- **Responsive Grids & Real Phone Chrome**: Use `repeat(auto-fit, minmax(min(<min>px, 100%), 1fr))` so narrow `320–360px` screens never overflow. On **desktop showcase viewports (`≥481px`)**, present the `390×844` mobile app inside a realistic thin hardware bezel with `9:41` status bar, Dynamic Island / notch, and bottom Home indicator so reviewers immediately perceive real-phone framing. On **real phone viewports (`<=480px`)**, **HIDE the outer bezel, fake `9:41` status bar, and fake Home indicator (`display: none`)** so native OS chrome never doubles up!

---

## 3. Navigation, Sheets & Direct-Manipulation Physics

- **Flat Primary Navigation**: Use a persistent bottom tab bar (`3–5` tabs max) for peer top-level views. Never hide core sections behind a side hamburger drawer when a tab bar fits. Keep the active tab unmistakable (filled icon + `brand.text` tint + label).
- **Predictable Stack & Scroll Restoration**: Drilling into a detail page pushes cleanly; pressing back/edge-swipe **restores exact list scroll offset, active filters, and map viewport**.
- **Bottom Sheets (The Mobile Workhorse)**:
  - Top corners `20dp` (`22dp` floating card), centered `36×4dp` drag handle (`surface.divider`), `16dp` content padding, bottom clearance above OS home indicator (`env(safe-area-inset-bottom)` / window insets).
  - Standard detents for map + list screens: **Peek** (`~22%` height — map dominates), **Half** (`~50%` — browse list while watching selected pin), **Full** (`~90%` — deep scan/search).
  - Dual action footer: side-by-side (`1fr` secondary `取消` + `2fr` primary `确认`, `12dp` gap).
  - Gesture physics ([emil/gestures/playbook.md](emil/gestures/playbook.md)): **1:1 pointer tracking** while finger is down (zero transition/spring lag!), velocity-seeded spring on release (dismiss on `~40%` distance **or** fast flick velocity), interruptible mid-flight (never CSS `@keyframes`!). On pure CSS edge sheets: `cubic-bezier(0.32, 0.72, 0, 1)` over `500ms`; small floating drawers: `~200ms`.
- **Gesture Conflict Rule**: One dominant gesture per axis per region. Horizontal chip scrollers inside a vertical bottom sheet must claim horizontal pan (`touch-action: pan-x` / swipe-ignore) so scrolling filters never drags the sheet closed.

---

## 4. Stateful Fieldwork & Offline Honesty

1. **Zero Mid-Task Data Loss**: Never trigger `Activity.recreate()`, full WebView reload, or unguarded state reset during live GPS tracking, walk-to-measure sessions, polygon vertex editing, or half-filled forms. Place appearance/skin switchers strictly inside Settings.
2. **Offline & Weak-Signal Resilience** (farms & rural areas have flaky 4G):
   - Show crisp, plain human status only when it affects user action (e.g., `未联网，已暂存本机，联网后自动同步` — never expose raw implementation jargon like `SQLite`/`本地缓存`/`离线可用` badge spam per D5!).
   - Keep loading indicators honest per `foundations/state-coverage.md`: `0–300ms` zero flash, `300ms–2s` skeleton/subtle spinner, `15s` "taking longer" notice, explicit retry with preserved form input on failure.
3. **Opaque Finger Proxy**: When users drag a map pin/vertex or fine-tune a slider, show a crisp reticle/offset label **above** the touch point so the finger never blocks exact placement.

---

## 5. Mobile Form & Card Discipline

- **Single Column Always** (except tiny coupled pairs like `省/市` or `单价/单位`). Never squeeze 3 inputs onto one `360px` row.
- **Zero Card-in-Card Nesting & Above-the-Fold Rhythm**: Place inputs/records inside clean `L2` white cards on `L0` neutral canvas, separated internally by `0.5dp` `surface.divider` inset hairlines — just like Apple Settings / Notes. Never stack 4–5 nested bordered boxes inside one feed card or oversize the top KPI block: aim for **`2.5–3.5` scannable cards visible above the fold** at `390×844` on primary feed screens!
- **Card Title Readability (Anti-1-Line-Amputation)**: Never squeeze `[thumbnail]` + `[title]` + `[status pill]` onto a single narrow row with 1-line `ellipsis` that amputates normal 14-char Chinese plot names (`北大荒建三江七星农场三分场...`)! Place the **status pill (+ crop/sample tag) on a compact top meta row** *above* the title so the title owns the full right-hand column width, AND use **2-line clamp (`-webkit-line-clamp: 2`)** on full-width scouting/detail cards (reserve 1-line `ellipsis` strictly for narrow 2-column grid tiles or native XML rows locked to one line by project rules).
- **KPI Count-to-Bar Parity & Secondary Sort**: Whenever a KPI header shows a multi-segment progress bar (e.g., red / amber / green), display the matching count for **every** segment (`紧急 2 | 待复查 2 | 正常 3`) — never drop `正常` while keeping its green segment. Print explicit units (`亩` / `块` / `米`) on every KPI sub-tile. Within identical priority tiers (e.g., two `紧急` plots), sort deterministically (largest area/damage or newest first).
- **Realistic Plot / Field Thumbnails**: When rendering agricultural/spatial thumbnails without live satellite tiles, craft clean vector plot polygons with dark aerial/terrain tint, white angled boundary stroke, subtle crop row lines, hatched pest/disease hotspot, and a crisp readable crop pill (`≥11–12px`, concentric radii per `D1`) — far clearer than generic plant icons or plain 3-line sketches.
- **Eliminate Filler Copy (`D5` Golden Delete Test)**: Every subtitle under a card title or instruction banner must survive: *"If I delete this line, can the user still finish the task?"* If yes, delete it. **Omit missing optional fields completely** (never print `未填写备注`, `暂无备注`, `备注：—`, or bordered empty chips!). Zero promo slogans, zero bottom `我是有底线的`.
- **Clean Tab Bar Active State**: Use ONE clear active treatment per tab (tinted pill behind icon + filled icon + `brand.text` label); ensure no top accent bar clips or protrudes above the `1px` top border of the tab bar.

### 5.5 Extreme-Skew Chart Honesty (Stats & Analytics Tabs)

When datasets span orders of magnitude (e.g., `12,480.5 亩` vs `8.5 亩` = `1,468×`):
1. **Honest Log₁₀ Axis**: **NEVER label a logarithmic axis origin as `0`** (`log₁₀(0)` is undefined!). Always start at **`1`**, use **localized plain Chinese power-of-10 ticks** extending **strictly above `max`** (for `12,480.5 亩`: `1 / 10 / 100 / 1千 / 1万 / 10万 亩` — never cap at `1万` below `12,480.5`, and do not mix English `1k/10k` into Chinese UI!), draw faint vertical decade reference lines inside bar tracks, and include a concise 1-line span caption (`最大 12,480.5 亩 · 最小 8.5 亩 · 跨度 1,468 倍`).
2. **Never Invert Visual Ink with Unlabeled Dual-Bars**: Do NOT render unlabeled hollow/nested bars where a huge `12,480.5 亩` urgent plot looks *emptier* than a tiny `145.2 亩` normal plot! Default to solid magnitude bars proportional to the stated metric; if also overlaying damaged area inside total area, pair a solid tinted base bar with a contrasting hatched inner segment **and an explicit inline legend**.
3. **Never Mis-Pair Area & Count Percentages**: Never print `12,792.5 亩 · 28.6%` when `28.6%` is the *plot count* share (`2/7`) instead of the area share (`96.2%`)! When count share and area share diverge sharply, display **BOTH `按地块数` and `按巡查面积（亩）` dual stacked bars** side-by-side (or explicitly write `块数 28.6% · 面积 96.2%`).
4. **Primary Chart Above the Fold**: Keep summary KPI compact enough that the **core comparison bar chart (at least 3–4 bars + axis ticks!) is immediately visible above the fold** on `390×844` — never bury the chart below tall prose banners!
5. **Strict Units**: Always format area in **1-decimal `亩`** (`642.0 亩`, `12,480.5 亩`) and distance in **integer `米`** (`3,250 米`, `3,300 米` — never silently switch to `3.3 km` unless requested!).
- **Right Virtual Keyboard Every Time**:
  - Numbers/codes (OTP, zip): `inputmode="numeric" pattern="[0-9]*"` (Web) / `TYPE_CLASS_NUMBER` (Android) — avoid `<input type="number">` spinners & stripped leading zeros.
  - Decimals (亩数, 金额): `inputmode="decimal"` / `numberDecimal`.
  - Phone: `type="tel"` / `phone`.
  - Mobile web input font size **`≥16px`** on `@media (pointer: coarse)` so iOS Safari never auto-zooms; **NEVER** set `user-scalable=no` or `maximum-scale=1` (accessibility violation!).
- **Keyboard-Safe CTA**: When the soft keyboard opens, keep the focused field + its inline error scrolled into view; keep primary submit button accessible above the keyboard (or smoothly scrollable).

---

## 6. Feedback, Haptics & Native Parity

- **Press Feedback (`≤120ms`)**: Solid buttons shift to `brand.solid_pressed` (plus subtle `scale(0.97)` if it does not shift layout bounds); list rows highlight with `surface.subtle` (or subtle Android ripple inside card bounds).
- **Restrained Haptics** (native iOS/Android):
  - *Selection tick*: segmented filter switch, snapping a sheet detent, picking a vertex.
  - *Light/medium impact*: saving a plot, dropping a measurement pin, completing sync.
  - *Warning notification*: opening destructive delete confirmation or invalid submit shake.
  - Never buzz on routine scrolling or every keystroke.
- **Platform Feel Quick Reference** (*subordinate to Rank 2 project design rules!*):

| Aspect | Android | iOS | Mobile Web / H5 / PWA |
| --- | --- | --- | --- |
| **Viewport / Safe Area** | Edge-to-edge + `WindowInsets` top/bottom/IME | SwiftUI safeArea insets / Home indicator | `viewport-fit=cover`, `height: 100dvh` (app) / `min-height: 100svh` (hero), `env(safe-area-inset-*)` |
| **Back Navigation** | System predictive back gesture + top-left back arrow | Left-edge swipe-back + top-left chevron | Predictable history stack + visible back control |
| **Lightweight Feedback** | Plain toast where specified by the project | Brief top/bottom pill toast (`role="status"`) | Non-blocking toast (`400ms`, swipe to dismiss on entry axis) |
| **Destructive Confirm** | `ConfirmDialog` (`status.danger` + `on_danger`) | Native destructive alert / action sheet | `<dialog>` centered or bottom sheet, danger CTA + cancel |
| **Typeface** | `sans-serif` (400/700) + `sans-serif-medium` (500) | SF Pro / PingFang SC | `-apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif` |
| **Theme Tokens** | `?attr/dsColor*` + `ThemeOverlay.*.SubDomain` | `@Environment(\.dsTheme)` | CSS Variables `[data-theme]` + `[data-domain="sub"]` |

---

## 7. Real-Device & Pre-Delivery Gate

Also run through [app-pre-delivery.md](app-pre-delivery.md) (ignoring upstream `--domain` CLI lines per `SKILL.md` §2.4):
- [ ] Tested at `360–375px` narrow phone, `390×844` standard phone, landscape, and large system font size (Dynamic Type / Android fontScale).
- [ ] Zero content hidden behind status bar, notch, bottom tab bar, home indicator, or soft keyboard.
- [ ] Zero layout overflow on `break-ui` matrix: `0` items, `1` item, `1,000+` items, long multi-word plot/owner names (full-width 2-line clamp on list cards; 1-line ellipsis on narrow compact tiles), missing optional metadata (**omit empty line — zero `未填写备注` / `—`!**), extreme numbers (`30,572,286.8 亩` never truncated).
- [ ] Outdoor legibility & a11y: status badges use **identical distinct non-color icons** (`▲`/`◷`/`✓`) across feed, filters, and stats; notes `≥13px` with `1px` crisp chip borders; **ALL `<input>/<textarea>/<select>` across ALL tabs (including inactive tabs!) `≥16px`** at `≤480px`.
- [ ] Stats chart honesty: `log₁₀` axis starts at `1` (never `0`), top tick `> max`, localized Chinese ticks (`1千/1万/10万`), no unlabeled hollow dual-bars, no mis-paired area + count%, chart visible above the fold at `390×844`.
- [ ] Zero emoji icons (unified Lucide/vector stroke weight + semantic tint); zero AI-generated decorative UI images.
- [ ] Both light and dark themes (and `sub_domain` overlay if used) checked independently for text contrast (`≥4.5:1` / APCA `|Lc| ≥ 60`), hairline dividers, and map invariant layers.
- [ ] Clearly note which checks were verified on real hardware vs emulator/browser code inspection (desktop DevTools cannot reproduce sticky hover, real tap delay, iOS keyboard zoom, or 120Hz opacity roughness).
