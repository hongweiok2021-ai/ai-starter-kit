#!/usr/bin/env python3
"""
UI Master mechanical craft checker (zero external dependencies).
Moves mechanically enforceable anti-slop & craft rules out of prose into code.

Usage:
  python3 check_ui_craft.py <file_or_dir> [--strict] [--json]

Modes:
  default   Backwards-compatible core rules (zero regression for existing CI/project gates).
  --strict  Adds PC Web System & Mobile App deep craft rules (zoom a11y, Android 8-hex guard,
            backdrop-filter blur reminder, sluggish ease-in, scale(0), layout/shadow transitions,
            clickable div/span, bare 100vh without dvh/svh, table tabular-nums, lorem ipsum).

Exit code: 0 if zero errors (warnings allowed), 1 if any error found, 2 on bad invocation.
"""

import json
import os
import re
import sys
from pathlib import Path

EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\u2600-\u27BF\u2728\u26A1\U0001F680\U0001F44B]"
)

RULES = [
    (
        "no-transition-all",
        "error",
        re.compile(r"transition\s*:\s*all\b|transition-all\b", re.I),
        "禁止 transition: all / transition-all，改为明确列出 transform/opacity/background-color 等属性",
    ),
    (
        "no-purple-blue-slop-gradient",
        "error",
        re.compile(
            r"(from-(purple|violet|indigo|fuchsia)-\d+\s+.*to-(blue|cyan|pink|purple|indigo)-\d+)"
            r"|(linear-gradient\([^)]*(#7c3aed|#8b5cf6|#6366f1|#a855f7)[^)]*(#3b82f6|#2563eb|#06b6d4|#ec4899))",
            re.I,
        ),
        "命中高危 AI 紫蓝渐变套路，请换成单色克制表面与 1 个低饱和强调色",
    ),
    (
        "no-gradient-text",
        "warning",
        re.compile(r"bg-clip-text|background-clip\s*:\s*text", re.I),
        "检测到渐变文字，普通页面慎用，优先用字阶与明度反差建层次",
    ),
    (
        "no-100vw-overflow",
        "warning",
        re.compile(r"(width\s*:\s*100vw|w-\[100vw\]|overflow-x\s*:\s*hidden)", re.I),
        "避免 100vw 与 overflow-x: hidden（易引发滚动条宽度错位或破坏 sticky），优先用 100% + overflow-x: clip",
    ),
    (
        "no-pure-black-canvas",
        "warning",
        re.compile(r"background(?:-color)?\s*:\s*(#000(?:000)?\b|black\b)", re.I),
        "检测到纯黑 #000000 底色，深色界面建议改用精密深炭灰（如 #08090A / #0F1115）配 4 层表面梯度",
    ),
    (
        "no-idle-pulse-ping",
        "warning",
        re.compile(r"\banimate-(pulse|ping|bounce)\b", re.I),
        "检测到无意义常驻闪烁/弹跳动画（animate-pulse/ping/bounce），除非真实加载骨架屏请删除",
    ),
    (
        "no-marketing-cliche-copy",
        "warning",
        re.compile(r"(Welcome back|Scroll to explore|New ✨|Beta 🚀|Powered by AI)", re.I),
        "检测到 AI 模板套话文案，请替换为直接、真实的业务文案",
    ),
]

STRICT_LINE_RULES = [
    (
        "no-disable-pinch-zoom",
        "error",
        re.compile(r"user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0+)?(?![0-9])", re.I),
        "禁止禁用用户缩放（user-scalable=no / maximum-scale=1）；若为防 iOS 输入框自动放大，请将输入框字号设为 >=16px",
    ),
    (
        "no-unconverted-android-8hex",
        "error",
        re.compile(r"#(?:4D000000|660E1712|A8121B15|1A000000|0E000000)\b", re.I),
        "检测到未转换的 Android #AARRGGBB 8 位色值（CSS 会误解析为 #RRGGBBAA），请转换为 rgba()（见 code/DESIGN.md §5）",
    ),
    (
        "no-lorem-ipsum",
        "error",
        re.compile(r"\blorem\s+ipsum\b", re.I),
        "禁止在界面中使用 Lorem ipsum 占位废话，请替换为真实业务文案",
    ),
    (
        "no-backdrop-blur-default",
        "warning",
        re.compile(r"(?:-webkit-)?backdrop-filter\s*:\s*[^;]*blur\(", re.I),
        "检测到 backdrop-filter: blur 磨砂玻璃；按 taste-profile.md 默认禁用（地图浮层改用 75%–85% 无模糊 HUD 染色半透明；用户本轮明确要求除外）",
    ),
    (
        "no-ease-in-ui",
        "warning",
        re.compile(r"(?:transition|animation)[^;]*\bease-in\b(?!-out)", re.I),
        "UI 动效避免 ease-in（起步迟钝），优先改用自定义 ease-out 曲线",
    ),
    (
        "no-scale-zero-entrance",
        "warning",
        re.compile(r"transform\s*:[^;]*\bscale\(\s*0(?:\.0+)?\s*\)", re.I),
        "避免 scale(0) 凭空弹出，建议改为 scale(0.95) + opacity: 0",
    ),
    (
        "no-layout-prop-transition",
        "warning",
        re.compile(
            r"transition(?:-property)?\s*:[^;]*\b(width|height|top|left|right|bottom|margin|padding|box-shadow)\b",
            re.I,
        ),
        "避免对触发布局重排或重绘的 CSS 属性（width/height/top/left/margin/padding/box-shadow）做过渡，优先仅动 transform/opacity/clip-path",
    ),
    (
        "no-clickable-div",
        "warning",
        re.compile(r"<(?:div|span)\b[^>]*\bonclick\s*=", re.I),
        "检测到可点击的 div/span（键盘 Tab 会跳过），请改用语义化 <button> 或 <a href>",
    ),
    (
        "no-outline-none-bare",
        "warning",
        re.compile(r"outline\s*:\s*(?:none|0)\b", re.I),
        "检测到 outline: none/0，请确认已为 :focus-visible 提供对比度 >=3:1 的替代焦点环",
    ),
    (
        "no-img-missing-alt",
        "error",
        re.compile(r"<img\b(?![^>]*\balt\s*=)[^>]*>", re.I),
        "检测到 <img> 缺少 alt 属性（装饰图请显式写 alt=\"\"）",
    ),
    (
        "no-side-tab-accent",
        "warning",
        re.compile(r"border-(?:left|inline-start)\s*:\s*[3-9](?:\.\d+)?px\s+solid\b", re.I),
        "检测到单侧粗强调边条（side-tab 模板套路），圆角卡片请改用整圈细边、柔和底色或前置图标",
    ),
    (
        "no-hard-offset-shadow",
        "warning",
        re.compile(r"box-shadow\s*:\s*[2-9]\d*px\s+[2-9]\d*px\s+0(?:px)?(?:\s+0(?:px)?)?\b", re.I),
        "检测到零模糊硬偏移块阴影（非新粗野主义风格请改用柔和偏移阴影或细描边）",
    ),
    (
        "no-eyebrow-kicker",
        "warning",
        re.compile(r"""class\s*=\s*["'][^"']*\b(?:eyebrow|kicker)\b""", re.I),
        "检测到 eyebrow/kicker 眉标类名；标题应靠字阶独立成立，避免装饰性眉标（见 craft-floor.md）",
    ),
    (
        "no-dead-hash-href",
        "warning",
        re.compile(r"""<a\b[^>]*href\s*=\s*["']#["']""", re.I),
        "检测到死链接 href=\"#\"；纯页面内动作请改用语义化 <button type=\"button\">",
    ),
    (
        "no-scroll-reveal-lib",
        "warning",
        re.compile(r"\b(?:data-aos|animate__animated|wow\.js)\b", re.I),
        "检测到滚动逐段入场模板库（易拖慢快速浏览），高频工具页应立即可见",
    ),
    (
        "no-sub-10px-font",
        "warning",
        re.compile(r"font-size\s*:\s*[1-9](?:\.\d+)?px\b", re.I),
        "检测到小于 10px 的极小字号（户外与桌面均难读），正文字号建议 >=12–14px，角标 >=10px",
    ),
]


def is_comment_only_line(line: str) -> bool:
    s = line.strip()
    return s.startswith("/*") or s.startswith("*") or s.startswith("//") or s.startswith("<!--")


def collect_files(target: Path):
    if target.is_file():
        return [target]
    files = []
    for root, dirs, names in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", ".next"}]
        for n in names:
            p = Path(root) / n
            if p.suffix.lower() in EXTS:
                files.append(p)
    return sorted(files)


def audit_file(path: Path, strict: bool = False):
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    findings = []

    for idx, line in enumerate(lines, 1):
        for rid, sev, pat, msg in RULES:
            if pat.search(line):
                findings.append({"file": str(path), "line": idx, "rule": rid, "severity": sev, "message": msg})
        # Check emoji used inside UI tags (heuristic: emoji near button/span/h1-h4/li/a)
        if EMOJI_RE.search(line) and re.search(r"<(button|a|h[1-4]|span|li|div|nav|label)\b", line, re.I):
            findings.append({
                "file": str(path),
                "line": idx,
                "rule": "no-emoji-icon",
                "severity": "warning",
                "message": "检测到 UI 标签内含 emoji，请确认未用 emoji 充当功能图标（图标统一用线性图标库如 Lucide）",
            })
        if strict and not is_comment_only_line(line):
            for rid, sev, pat, msg in STRICT_LINE_RULES:
                if pat.search(line):
                    findings.append({"file": str(path), "line": idx, "rule": rid, "severity": sev, "message": msg})

    # Whole-file structural checks (CSS / HTML with styles)
    has_css = path.suffix.lower() in {".css", ".scss"} or "<style" in text.lower()
    if has_css:
        if re.search(r"transition|@keyframes|animation", text, re.I) and "prefers-reduced-motion" not in text:
            findings.append({
                "file": str(path),
                "line": 1,
                "rule": "require-reduced-motion",
                "severity": "error",
                "message": "文件包含动效但缺少 @media (prefers-reduced-motion: reduce) 兜底",
            })
        if re.search(r"<button|<a\s|<input", text, re.I) and "focus-visible" not in text:
            findings.append({
                "file": str(path),
                "line": 1,
                "rule": "require-focus-visible",
                "severity": "error",
                "message": "页面含交互控件但缺少 :focus-visible 键盘焦点样式",
            })
        if ":root" not in text and "@theme" not in text and "--" not in text:
            findings.append({
                "file": str(path),
                "line": 1,
                "rule": "require-css-tokens",
                "severity": "warning",
                "message": "未检测到 :root / @theme CSS 变量定义，请先集中锁死设计 Token 避免零散硬编码",
            })

        if strict:
            if re.search(r":\s*100vh\b", text, re.I) and not re.search(r"100(?:d|s)vh\b", text, re.I):
                findings.append({
                    "file": str(path),
                    "line": 1,
                    "rule": "prefer-dvh-over-100vh",
                    "severity": "warning",
                    "message": "检测到裸 100vh 且未配 100dvh/100svh（移动端浏览器地址栏易裁切底栏），建议应用壳用 100dvh、首屏用 100svh",
                })
            if re.search(r"<table\b", text, re.I) and "tabular-nums" not in text and "tnum" not in text:
                findings.append({
                    "file": str(path),
                    "line": 1,
                    "rule": "require-tabular-nums-table",
                    "severity": "warning",
                    "message": "检测到 <table> 但缺少 tabular-nums / tnum 等宽数字声明，数值列可能纵向错位",
                })
            if (re.search(r"\.hidden\s*=|\shidden(?=[\s>])", text) and
                    re.search(r"display\s*:\s*(?:inline-)?(?:flex|grid)\b", text, re.I) and
                    "[hidden]" not in text):
                findings.append({
                    "file": str(path),
                    "line": 1,
                    "rule": "require-hidden-attr-reset",
                    "severity": "warning",
                    "message": "文件使用了 HTML hidden 属性且含 flex/grid 布局，建议加 [hidden] { display: none !important; } 防止作者 display 覆盖 hidden",
                })

    return findings


def main():
    args = sys.argv[1:]
    if not args or args[0] in {"-h", "--help"}:
        print("Usage: python3 check_ui_craft.py <file_or_dir> [--strict] [--json]", file=sys.stderr)
        sys.exit(2)

    flags = {a for a in args if a.startswith("--")}
    positional = [a for a in args if not a.startswith("--")]
    unknown = flags - {"--strict", "--json"}
    if not positional or unknown:
        print(f"Invalid arguments. Unknown flags: {sorted(unknown)}", file=sys.stderr)
        sys.exit(2)

    target = Path(positional[0])
    as_json = "--json" in flags
    strict = "--strict" in flags
    if not target.exists():
        print(f"Path not found: {target}", file=sys.stderr)
        sys.exit(2)

    all_findings = []
    files = collect_files(target)
    for f in files:
        all_findings.extend(audit_file(f, strict=strict))

    errors = [x for x in all_findings if x["severity"] == "error"]
    warnings = [x for x in all_findings if x["severity"] == "warning"]

    if as_json:
        print(json.dumps({
            "mode": "strict" if strict else "default",
            "files_scanned": len(files),
            "summary": {"errors": len(errors), "warnings": len(warnings)},
            "findings": all_findings,
        }, ensure_ascii=False, indent=2))
    else:
        suffix = " [strict]" if strict else ""
        print(f"Scanned {len(files)} file(s){suffix}: {len(errors)} error(s), {len(warnings)} warning(s)")
        for item in all_findings:
            tag = "ERROR" if item["severity"] == "error" else "WARN "
            print(f"  [{tag}] {item['file']}:{item['line']} ({item['rule']}) -> {item['message']}")

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
