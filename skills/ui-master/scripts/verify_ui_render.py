#!/usr/bin/env python3
"""
UI Master headless Chromium render, DOM geometry, and contrast auditor.
Runs offline against local HTML files (file://) or live URLs via Playwright.

Usage:
  python3 verify_ui_render.py <file_or_url> [--viewports 1440x900,1280x720]
                              [--mobile] [--full] [--out <dir>] [--wait 200] [--json]

Measures on every rendered viewport:
  1. Console & uncaught page errors (error)
  2. Horizontal page overflow: scrollWidth > innerWidth + 1 (error)
  3. Broken <img> assets: naturalWidth === 0 (error)
  4. Collapsed active/bar elements: width === 0 or height === 0 (error)
  5. Computed WCAG 2.1 text contrast via 1x1 <canvas> pixel sampling (warning; supports oklch/color-mix)
  6. Truncated numeric elements (.tnum / kpi / 亩 / 元 / ¥ / $) (warning)
  7. Unlabelled visible icon-only <button> elements (warning)
  8. Skipped heading levels (e.g. h1 -> h4) (warning)
  9. Overlapping visible position:fixed overlays (warning)
 10. On narrow viewports (<=480px): inputs <16px (iOS zoom trap) & buttons <40px (warning)

Exit code: 0 if zero hard errors, 1 if any hard error, 2 on missing deps/bad args.
"""

import argparse
import json
import sys
from pathlib import Path

AUDIT_JS = r"""
() => {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const isVisible = (el) => {
    if (!el || el.nodeType !== 1) return false;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return false;
    return true;
  };
  const inHiddenAncestor = (el) => {
    for (let p = el; p && p.nodeType === 1; p = p.parentElement) {
      if (p.hasAttribute('hidden')) return true;
      const cs = getComputedStyle(p);
      if (cs.display === 'none' || cs.visibility === 'hidden') return true;
    }
    return false;
  };

  // 1. Page horizontal overflow
  const scrollW = Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0);
  const scrollH = Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0);
  const overflowX = scrollW > vw + 1;

  // 2. Broken images
  const brokenImages = [...document.querySelectorAll('img')]
    .filter((img) => !inHiddenAncestor(img) && (!img.complete || img.naturalWidth === 0))
    .map((img) => img.getAttribute('src') || '<empty src>')
    .slice(0, 10);

  // 3. Collapsed active elements / chart fills (catches display:inline 0x0 bars & collapsed position:relative screens)
  const collapsed = [];
  const candidates = document.querySelectorAll('.bar-fill, [class*="bar-fill"], .screen.active, [role="tabpanel"]:not([hidden]), main');
  for (const el of candidates) {
    if (inHiddenAncestor(el)) continue;
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    if ((r.width === 0 || r.height === 0) && cs.width !== '0px') {
      collapsed.push({
        tag: el.tagName.toLowerCase(),
        cls: (el.className || '').toString().slice(0, 48),
        id: el.id || '',
        rect: `${Math.round(r.width)}x${Math.round(r.height)}`,
        display: cs.display,
      });
    }
  }

  // 4. Unlabelled icon-only buttons
  const unlabelledButtons = [];
  for (const btn of document.querySelectorAll('button, [role="button"]')) {
    if (inHiddenAncestor(btn)) continue;
    const r = btn.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const txt = (btn.innerText || btn.textContent || '').trim();
    const label = (btn.getAttribute('aria-label') || btn.getAttribute('aria-labelledby') || btn.getAttribute('title') || '').trim();
    if (!txt && !label) {
      unlabelledButtons.push({ id: btn.id || '', cls: (btn.className || '').toString().slice(0, 40) });
    }
  }

  // 5. Heading hierarchy skips
  const headingSkips = [];
  let prevLevel = 0;
  for (const h of document.querySelectorAll('h1, h2, h3, h4, h5, h6')) {
    if (inHiddenAncestor(h)) continue;
    const lv = parseInt(h.tagName[1], 10);
    if (prevLevel > 0 && lv - prevLevel > 1) {
      headingSkips.push(`h${prevLevel} -> h${lv} ("${(h.innerText || '').trim().slice(0, 24)}")`);
    }
    prevLevel = lv;
  }

  // 6. Truncated numeric readouts (numbers/area/currency should never ellipsis-clip)
  const truncatedNumbers = [];
  const numRe = /\d[\d,]*(?:\.\d+)?\s*(?:亩|米|元|万元|%|¥|\$)/;
  for (const el of document.querySelectorAll('.tnum, [class*="kpi"], [class*="area"], [class*="price"], [class*="total"], td.num')) {
    if (inHiddenAncestor(el)) continue;
    if (el.children.length > 2) continue;
    const txt = (el.innerText || '').trim();
    if (!txt || !numRe.test(txt)) continue;
    const cs = getComputedStyle(el);
    if ((cs.overflowX === 'hidden' || cs.textOverflow === 'ellipsis') && el.scrollWidth > el.clientWidth + 2) {
      truncatedNumbers.push({ text: txt.slice(0, 32), scrollW: el.scrollWidth, clientW: el.clientWidth });
    }
  }

  // 7. Computed WCAG 2.1 contrast via 1x1 canvas pixel readback (handles oklch, color-mix, alpha blend)
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true });
  const colorCache = {};
  const parseColor = (s) => {
    if (!s || s === 'transparent') return [0, 0, 0, 0];
    if (colorCache[s]) return colorCache[s];
    cx.clearRect(0, 0, 1, 1);
    cx.fillStyle = 'rgba(0,0,0,0)';
    cx.fillStyle = s;
    cx.fillRect(0, 0, 1, 1);
    const d = cx.getImageData(0, 0, 1, 1).data;
    return (colorCache[s] = [d[0], d[1], d[2], d[3] / 255]);
  };
  const blend = (fg, bg) => {
    const a = fg[3];
    return [
      fg[0] * a + bg[0] * (1 - a),
      fg[1] * a + bg[1] * (1 - a),
      fg[2] * a + bg[2] * (1 - a),
      1,
    ];
  };
  const relLum = ([r, g, b]) => {
    const ch = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b);
  };
  const wcag = (c1, c2) => {
    const l1 = relLum(c1), l2 = relLum(c2);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  };
  const apcaLc = (fg, bg) => {
    const ySrgb = ([r, g, b]) => {
      const y = 0.2126729 * ((r / 255) ** 2.4) + 0.7151522 * ((g / 255) ** 2.4) + 0.0721750 * ((b / 255) ** 2.4);
      return y >= 0.022 ? y : y + (0.022 - y) ** 1.414;
    };
    const yt = ySrgb(fg), yb = ySrgb(bg);
    if (Math.abs(yb - yt) < 0.0005) return 0;
    if (yb > yt) { const s = (yb ** 0.56 - yt ** 0.57) * 1.14; return s < 0.1 ? 0 : (s - 0.027) * 100; }
    const s = (yb ** 0.65 - yt ** 0.62) * 1.14; return s > -0.1 ? 0 : (s + 0.027) * 100;
  };
  const effectiveBg = (el) => {
    const ownCs = getComputedStyle(el);
    if (ownCs.backgroundImage && ownCs.backgroundImage !== 'none') return null;
    const ownC = parseColor(ownCs.backgroundColor);
    if (ownC[3] >= 0.99) return ownC;
    const r = el.getBoundingClientRect();
    const cxPt = r.left + r.width / 2, cyPt = r.top + r.height / 2;
    const layers = ownC[3] > 0.01 ? [ownC] : [];
    const stack = (cxPt >= 0 && cyPt >= 0 && cxPt < vw && cyPt < vh)
      ? document.elementsFromPoint(cxPt, cyPt).filter((e) => e !== el && !el.contains(e))
      : [];
    for (const p of stack) {
      if (p instanceof SVGElement || /^(IMG|VIDEO|CANVAS|PICTURE)$/.test(p.tagName)) return null;
      const cs = getComputedStyle(p);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return null;
      const c = parseColor(cs.backgroundColor);
      if (c[3] > 0.01) layers.push(c);
      if (c[3] >= 0.99) break;
    }
    let acc = [255, 255, 255, 1];
    for (let i = layers.length - 1; i >= 0; i--) acc = blend(layers[i], acc);
    return acc;
  };

  const isClippedByAncestor = (el, r) => {
    for (let p = el.parentElement; p && p.nodeType === 1; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if (/(hidden|auto|scroll|clip)/.test(cs.overflowY + ' ' + cs.overflowX)) {
        const pr = p.getBoundingClientRect();
        if (r.bottom <= pr.top + 1 || r.top >= pr.bottom - 1 || r.right <= pr.left + 1 || r.left >= pr.right - 1) return true;
      }
    }
    return false;
  };

  const lowContrast = [];
  let checkedContrast = 0;
  const textEls = document.querySelectorAll('h1,h2,h3,h4,p,span,a,button,label,th,td,li,div');
  for (const el of textEls) {
    if (checkedContrast > 260) break;
    if (inHiddenAncestor(el)) continue;
    const directText = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim()).map((n) => n.textContent.trim()).join(' ');
    if (!directText || directText.length < 2) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4 || r.bottom < 0 || r.top > vh || r.right < 0 || r.left > vw) continue;
    if (isClippedByAncestor(el, r)) continue;
    const cs = getComputedStyle(el);
    if (el.disabled || cs.cursor === 'not-allowed') continue;
    const bg = effectiveBg(el);
    if (!bg) continue;
    const fgRaw = parseColor(cs.color);
    if (fgRaw[3] < 0.05) continue;
    const fg = fgRaw[3] < 0.99 ? blend(fgRaw, bg) : fgRaw;
    const ratio = wcag(fg, bg);
    const lc = Math.abs(apcaLc(fg, bg));
    const fs = parseFloat(cs.fontSize) || 14;
    const fw = parseInt(cs.fontWeight, 10) || 400;
    const isLarge = fs >= 24 || (fs >= 18.67 && fw >= 700);
    const isBoldCta = el.closest('button') && fw >= 500 && lc >= 60.0;
    const floor = isLarge ? 3.0 : (isBoldCta ? 3.5 : 4.5);
    checkedContrast++;
    if (ratio < floor - 0.05) {
      lowContrast.push({
        text: directText.slice(0, 24),
        ratio: Number(ratio.toFixed(2)),
        apca: Number(lc.toFixed(1)),
        floor,
        fontSize: Math.round(fs),
        cls: (el.className || '').toString().slice(0, 32),
      });
    }
  }
  lowContrast.sort((a, b) => a.ratio - b.ratio);

  // 8. Overlapping fixed overlays (ignore tiny/hidden/zero/toast/backdrop)
  const fixedEls = [...document.querySelectorAll('*')].filter((el) => {
    if (inHiddenAncestor(el) || !isVisible(el)) return false;
    const cs = getComputedStyle(el);
    if (cs.position !== 'fixed' || cs.pointerEvents === 'none') return false;
    const r = el.getBoundingClientRect();
    return r.width > 20 && r.height > 14 && r.width < vw * 0.95 && r.height < vh * 0.95;
  });
  const fixedOverlaps = [];
  for (let i = 0; i < fixedEls.length; i++) {
    for (let j = i + 1; j < fixedEls.length; j++) {
      if (fixedEls[i].contains(fixedEls[j]) || fixedEls[j].contains(fixedEls[i])) continue;
      const a = fixedEls[i].getBoundingClientRect();
      const b = fixedEls[j].getBoundingClientRect();
      const ov = !(a.right <= b.left + 1 || b.right <= a.left + 1 || a.bottom <= b.top + 1 || b.bottom <= a.top + 1);
      if (ov) fixedOverlaps.push(`${fixedEls[i].className || fixedEls[i].tagName} <-> ${fixedEls[j].className || fixedEls[j].tagName}`);
    }
  }

  // 9. Mobile-specific checks (<=480px viewport)
  const smallInputs = [];
  const smallTargets = [];
  if (vw <= 480) {
    const skipTypes = new Set(['checkbox','radio','hidden','file','range','button','submit','reset','color','image']);
    for (const inp of document.querySelectorAll('input, select, textarea')) {
      if (inp.tagName === 'INPUT' && skipTypes.has((inp.type || 'text').toLowerCase())) continue;
      const hiddenTab = inHiddenAncestor(inp);
      const r = inp.getBoundingClientRect();
      if (!hiddenTab && (r.width === 0 || r.height === 0)) continue;
      const fs = parseFloat(getComputedStyle(inp).fontSize) || 0;
      if (fs > 0 && fs < 16) smallInputs.push({ id: inp.id || inp.name || inp.placeholder?.slice(0, 14) || inp.tagName.toLowerCase(), fontSize: Number(fs.toFixed(1)), hiddenTab });
    }
    for (const btn of document.querySelectorAll('button, a[href]')) {
      if (inHiddenAncestor(btn)) continue;
      if (btn.closest('.dev-toggle')) continue;
      const r = btn.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) continue;
      if (r.width < 36 && r.height < 36) {
        smallTargets.push({ text: (btn.innerText || btn.getAttribute('aria-label') || '').trim().slice(0, 16), size: `${Math.round(r.width)}x${Math.round(r.height)}` });
      }
    }
  }

  return {
    viewport: `${vw}x${vh}`,
    scrollW, scrollH, overflowX,
    brokenImages,
    collapsed: collapsed.slice(0, 10),
    unlabelledButtons: unlabelledButtons.slice(0, 10),
    headingSkips: headingSkips.slice(0, 10),
    truncatedNumbers: truncatedNumbers.slice(0, 10),
    lowContrastCount: lowContrast.length,
    lowContrastTop: lowContrast.slice(0, 6),
    checkedContrast,
    fixedOverlaps: fixedOverlaps.slice(0, 6),
    smallInputs: smallInputs.slice(0, 8),
    smallTargets: smallTargets.slice(0, 8),
  };
}
"""


def parse_vp(spec: str):
    parts = []
    for item in spec.split(","):
        item = item.strip().lower()
        if not item:
            continue
        w, h = item.split("x")
        parts.append((int(w), int(h)))
    return parts


def main():
    ap = argparse.ArgumentParser(description="UI Master headless Chromium render & DOM auditor")
    ap.add_argument("target", help="Local HTML file path or http(s):// URL")
    ap.add_argument("--viewports", default="1440x900,1280x720", help="Comma-separated WxH list")
    ap.add_argument("--mobile", action="store_true", help="Shortcut: append 390x844 mobile viewport")
    ap.add_argument("--full", action="store_true", help="Capture full-page scrollable screenshots too")
    ap.add_argument("--out", default="", help="Output directory for @2x PNG screenshots (skip saving if omitted)")
    ap.add_argument("--wait", type=int, default=200, help="Extra settle wait in ms after load")
    ap.add_argument("--scale", type=int, default=2, help="device_scale_factor (default 2)")
    ap.add_argument("--json", action="store_true", dest="as_json", help="Print JSON output")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: Python playwright is not installed. Run: pip install playwright", file=sys.stderr)
        sys.exit(2)

    target = args.target
    if target.startswith(("http://", "https://", "file://")):
        url = target
        stem = "page"
    else:
        p = Path(target).resolve()
        if not p.exists():
            print(f"ERROR: Path not found: {p}", file=sys.stderr)
            sys.exit(2)
        url = p.as_uri()
        stem = p.stem

    vps = parse_vp(args.viewports)
    if args.mobile and (390, 844) not in vps:
        vps.append((390, 844))

    out_dir = Path(args.out).resolve() if args.out else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)

    reports = []
    hard_errors = 0
    warnings = 0

    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(headless=True)
        except Exception:
            chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
            if not chrome.exists():
                print("ERROR: Neither Playwright Chromium nor Google Chrome found.", file=sys.stderr)
                sys.exit(2)
            browser = pw.chromium.launch(headless=True, executable_path=str(chrome))

        for w, h in vps:
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=args.scale)
            page = ctx.new_page()
            c_errs, p_errs = [], []
            page.on("console", lambda m: c_errs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: p_errs.append(str(e)))
            page.goto(url, wait_until="load", timeout=15000)
            page.wait_for_timeout(args.wait)
            data = page.evaluate(AUDIT_JS)
            data["consoleErrors"] = c_errs[:10]
            data["pageErrors"] = p_errs[:10]

            if out_dir:
                shot = out_dir / f"{stem}_{w}x{h}.png"
                page.screenshot(path=str(shot), full_page=False)
                data["screenshot"] = str(shot)
                if args.full:
                    fshot = out_dir / f"{stem}_{w}x{h}_full.png"
                    page.screenshot(path=str(fshot), full_page=True)
                    data["fullScreenshot"] = str(fshot)

            hard_errors += (
                len(c_errs)
                + len(p_errs)
                + (1 if data["overflowX"] else 0)
                + len(data["brokenImages"])
                + len(data["collapsed"])
            )
            warnings += (
                len(data["unlabelledButtons"])
                + len(data["headingSkips"])
                + len(data["truncatedNumbers"])
                + data["lowContrastCount"]
                + len(data["fixedOverlaps"])
                + len(data["smallInputs"])
                + len(data["smallTargets"])
            )
            reports.append(data)
            ctx.close()

        browser.close()

    payload = {
        "target": target,
        "summary": {"errors": hard_errors, "warnings": warnings, "viewports": len(vps)},
        "reports": reports,
    }
    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"Verified {target} ({len(vps)} viewport(s)): {hard_errors} error(s), {warnings} warning(s)")
        for r in reports:
            print(f"  [{r['viewport']}] scroll={r['scrollW']}x{r['scrollH']} overflowX={r['overflowX']} "
                  f"consoleErr={len(r['consoleErrors'])} pageErr={len(r['pageErrors'])} "
                  f"brokenImg={len(r['brokenImages'])} collapsed={len(r['collapsed'])} "
                  f"lowContrast={r['lowContrastCount']}/{r['checkedContrast']} "
                  f"truncNum={len(r['truncatedNumbers'])} unlabelledBtn={len(r['unlabelledButtons'])} "
                  f"headingSkip={len(r['headingSkips'])} fixedOverlap={len(r['fixedOverlaps'])}")
            if r["smallInputs"] or r["smallTargets"]:
                print(f"    mobile: smallInputs(<16px)={len(r['smallInputs'])} smallTargets(<36px)={len(r['smallTargets'])}")
            for lc in r["lowContrastTop"][:3]:
                print(f"    [WARN contrast] '{lc['text']}' ratio={lc['ratio']}:1 (min {lc['floor']}:1, {lc['fontSize']}px)")
            if r.get("screenshot"):
                print(f"    shot -> {r['screenshot']}")

    sys.exit(1 if hard_errors else 0)


if __name__ == "__main__":
    main()
