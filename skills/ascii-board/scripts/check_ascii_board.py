#!/usr/bin/env python3
"""校验 ASCII 视觉仪表盘是否符合跨字体零错位与防折行红线。

用法：
  python3 scripts/check_ascii_board.py path/to/board.txt
  python3 scripts/check_ascii_board.py --stdin < board.txt
  python3 scripts/check_ascii_board.py --self-test
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

MAX_VISUAL_COLS = 44
MAX_BLOCK_LINES = 12
CAGE_PATTERN = re.compile(r"(?:\+[-=]{2,}\+|[┌┐┘╔╗╚╝]|└─+┘)")
CROSSBAR_CHARS = set("┼╪╫╬")
MIXED_BLOCK_SHADES = ("█", "░")


def is_emoji_like(ch: str) -> bool:
    cp = ord(ch)
    if (
        0x1F300 <= cp <= 0x1FAFF
        or 0x2600 <= cp <= 0x27BF
        or cp in {0xFE0F, 0x200D}
    ):
        return True
    return False


def char_visual_width(ch: str) -> int:
    if is_emoji_like(ch):
        return 2
    ea = unicodedata.east_asian_width(ch)
    if ea in ("F", "W"):
        return 2
    return 1


def visual_width(line: str) -> int:
    return sum(char_visual_width(ch) for ch in line)


def cjk_ascii_signature(text: str) -> tuple[int, int, int]:
    """返回 (全角中文与全角空格数, 半角字符数, emoji数)，用于校验跨字体同构对齐。"""
    wide = 0
    narrow = 0
    emoji = 0
    for ch in text:
        if is_emoji_like(ch):
            emoji += 1
        elif unicodedata.east_asian_width(ch) in ("F", "W"):
            wide += 1
        else:
            narrow += 1
    return (wide, narrow, emoji)


def check_board(text: str, *, max_cols: int = MAX_VISUAL_COLS, max_lines: int = MAX_BLOCK_LINES) -> list[str]:
    errors: list[str] = []
    raw_lines = text.splitlines()
    # 去掉首尾空行
    while raw_lines and not raw_lines[0].strip():
        raw_lines.pop(0)
    while raw_lines and not raw_lines[-1].strip():
        raw_lines.pop()

    if not raw_lines:
        return ["空输入：未检测到任何图板内容"]

    if len(raw_lines) > max_lines:
        errors.append(f"总行数 {len(raw_lines)} 超过上限 {max_lines} 行，请精简或折叠正常项")

    pipe_groups: list[list[tuple[int, str, str]]] = []
    current_group: list[tuple[int, str, str]] = []
    has_crossbar_with_cjk = False
    has_cjk_pipe = False
    has_full_block = False
    has_light_shade = False

    for idx, line in enumerate(raw_lines, start=1):
        w = visual_width(line)
        if w > max_cols:
            errors.append(f"第 {idx} 行视觉宽度 {w} 列，超过上限 {max_cols} 列：{line}")

        if CAGE_PATTERN.search(line):
            errors.append(f"第 {idx} 行包含禁用铁笼外框字符：{line}")

        if any(ch in CROSSBAR_CHARS for ch in line):
            has_crossbar_with_cjk = True

        if "█" in line:
            has_full_block = True
        if "░" in line:
            has_light_shade = True

        if "│" in line:
            left, right = line.split("│", 1)
            wide, narrow, emoji = cjk_ascii_signature(left)
            if emoji > 0:
                errors.append(f"第 {idx} 行在竖线 │ 左侧出现 emoji，跨终端必错位：{line}")
            if wide > 0:
                has_cjk_pipe = True
            current_group.append((idx, left, right))
        else:
            if current_group:
                pipe_groups.append(current_group)
                current_group = []

    if current_group:
        pipe_groups.append(current_group)

    if has_crossbar_with_cjk and has_cjk_pipe:
        errors.append("中文对齐列不可配 ┼ 交叉横线（macOS 等宽字体下必错位），请改用纯横线 ─")

    if has_full_block and has_light_shade:
        errors.append("检测到 █ 与 ░ 混排，部分系统回退字体宽度不等，请改用纯 ASCII [#####]/[-----]")

    for group in pipe_groups:
        if len(group) < 2:
            continue
        base_idx, base_left, _ = group[0]
        base_sig = cjk_ascii_signature(base_left)[:2]
        for idx, left, _ in group[1:]:
            sig = cjk_ascii_signature(left)[:2]
            if sig != base_sig:
                errors.append(
                    f"第 {idx} 行竖线左侧配比 (全角{sig[0]}, 半角{sig[1]}) "
                    f"与第 {base_idx} 行 (全角{base_sig[0]}, 半角{base_sig[1]}) 不一致，"
                    f"在非 2:1 字体下必错位：{left}│"
                )

    return errors


def extract_fenced_text_blocks(markdown_text: str) -> list[str]:
    return re.findall(r"```text\s*\n(.*?)\n```", markdown_text, flags=re.DOTALL)


def run_self_test() -> int:
    # 1. 验证 templates.md 中的 5 套正例全部通过
    templates_path = Path(__file__).resolve().parent.parent / "references" / "templates.md"
    if not templates_path.is_file():
        print(f"FAIL: 缺少模板文件 {templates_path}")
        return 1
    md = templates_path.read_text(encoding="utf-8")
    good_section = md.split("## 6.", 1)[0]
    good_blocks = extract_fenced_text_blocks(good_section)
    if len(good_blocks) < 5:
        print(f"FAIL: 期望至少 5 套正例模板，实际仅找到 {len(good_blocks)} 套")
        return 1
    for i, blk in enumerate(good_blocks, start=1):
        errs = check_board(blk)
        if errs:
            print(f"FAIL: 正例模板 {i} 未通过校验：{errs}")
            return 1

    # 2. 验证 5 类坏例全部被精准拦截
    bad_cases = [
        (
            "铁笼外框",
            "+----------------+\n| 电脑版 | 0     |\n+----------------+",
            "铁笼",
        ),
        (
            "中英混排错位",
            "电脑版 │ 0 🟢\niOS    │ 5 🔴",
            "配比",
        ),
        (
            "中文列配┼交叉线",
            "端别　 │ 数量\n───────┼─────\n电脑版 │ 0",
            "交叉横线",
        ),
        (
            "竖线左侧放emoji",
            "🟢 电脑版 │ 0\n🔴 苹果端 │ 5",
            "emoji",
        ),
        (
            "█与░混排",
            "电脑版 │ ░░░░░ 0\n苹果端 │ █████ 5",
            "混排",
        ),
        (
            "超宽44列",
            "电脑版 │ " + "很长" * 20,
            "超过上限",
        ),
    ]
    for label, sample, expected_kw in bad_cases:
        errs = check_board(sample)
        if not errs or not any(expected_kw in e for e in errs):
            print(f"FAIL: 坏例「{label}」未被预期拦截，实际输出：{errs}")
            return 1

    print(f"PASS: {len(good_blocks)} 套正例全部通过，{len(bad_cases)} 类坏例全部拦截。")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 ASCII 视觉仪表盘对齐与排版规范")
    parser.add_argument("file", nargs="?", help="待校验的文本文件路径")
    parser.add_argument("--stdin", action="store_true", help="从标准输入读取")
    parser.add_argument("--self-test", action="store_true", help="运行内置正反用例自测")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if args.stdin:
        content = sys.stdin.read()
    elif args.file:
        content = Path(args.file).read_text(encoding="utf-8")
    else:
        parser.print_help()
        return 2

    errors = check_board(content)
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 1
    print("PASS: 对齐、宽度与去噪音检查全部通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
