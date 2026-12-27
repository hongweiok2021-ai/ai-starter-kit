"""从手册旁的 skills 文件夹安装完整技能，保留已有的同名目录。"""

import argparse
import hashlib
import json
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path


SOURCE = Path(__file__).resolve().parent
NAMES = (
    "eli5", "bro", "grill-me", "clean-intent", "sharpen",
    "deep-research", "mentor", "how", "why", "unslop", "teach",
    "anatomy", "huashu-design", "seed-audio-1-5-pe", "reframe", "ui-master",
    "stop-slop", "ian-xiaohei-illustrations", "readme-master",
    "real-need", "in-your-own-words", "you-decide", "max", "ascii-board", "ketchup",
)
REQUIRED = {
    **{name: ("agents/openai.yaml",) for name in (
        "bro", "grill-me", "sharpen", "how", "why", "unslop", "teach", "reframe",
    )},
    "mentor": ("agents/openai.yaml",),
    "in-your-own-words": ("agents/openai.yaml",),
    "real-need": ("agents/openai.yaml",),
    "you-decide": ("agents/openai.yaml",),
    "max": ("agents/openai.yaml",),
    "ascii-board": ("agents/openai.yaml", "references/templates.md", "scripts/check_ascii_board.py"),
    "ketchup": ("agents/openai.yaml",),
    "deep-research": ("LICENSE",),
    "anatomy": ("LICENSE", "agents/openai.yaml", "references/3d.md", "references/verify.md",
                "examples/push-button/build.mjs", "examples/push-button/push-button.html",
                "scripts/capture.mjs", "scripts/drive.mjs", "scripts/turn-check.mjs",
                "kit/iso-kit.mjs", "kit/turn.mjs", "scripts/inline-kit.mjs",
                "references/kit.md", "examples/dial-indicator/build.mjs"),
    "seed-audio-1-5-pe": (
        "references/acoustic-lexicon.md", "references/api-rules.md",
        "references/sound-writing-guide.md", "references/troubleshooting.md",
    ),
    "huashu-design": (
        "LICENSE", "references/modules/motion.md", "references/motion-stage.md",
        "references/motion-craft.md", "scripts/hd.py", "scripts/offline.py",
        "assets/animations.jsx", "assets/narration_stage.jsx", "assets/vendor/babel.min.js",
        "assets/vendor/react.production.min.js", "assets/vendor/react-dom.production.min.js",
        "assets/style-specimens/xhs/_kit/stickers/LICENSE.md", "demos/c3-motion-design.html",
    ),
    "ui-master": ("references/spatial-and-type-grammar.md", "THIRD_PARTY_NOTICES.md", "licenses/APACHE-2.0.txt",
                  "references/impeccable/craft-floor.md", "references/brands/INDEX.md",
                  "references/emil/animate/playbook.md", "references/foundations/laws-of-ux.md",
                  *("references/" + stem + ".md" for stem in (
                      "app-pre-delivery", "design-dials-and-gates", "mobile-app-craft",
                      "pc-web-systems", "polish-checklist", "quick-reference",
                      "taste-profile", "timeless-foundations", "web-layout-craft",
                  )),
                  "scripts/check_ui_craft.py",
                  "scripts/verify_ui_render.py"),
    "ian-xiaohei-illustrations": (
        "LICENSE", "NOTICE.md", "agents/openai.yaml",
        "references/style-dna.md", "references/xiaohei-ip.md",
        "references/composition-patterns.md", "references/prompt-template.md",
        "references/qa-checklist.md",
        *("assets/examples/" + filename for filename in (
            "01-two-breakpoints.png", "02-minimum-loop.png", "03-sort-by-purpose.png",
            "04-one-fish-many-uses.png", "05-handoff-path.png", "06-three-sources.png",
            "07-three-content-jobs.png", "08-handoff-copy-toolbox.png",
            "09-common-pits-no-title.png", "10-information-well.png", "11-idea-press.png",
            "12-content-fermentation.png", "13-system-bearing.png", "14-trust-bridge.png",
        )),
    ),
}


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def files(folder):
    """只接受本目录内的普通文件，保留子目录结构。"""
    if linked(folder) or not folder.is_dir():
        raise ValueError(f"目录异常或指向其他位置 {folder}")
    found = {}
    for entry in folder.iterdir():
        if entry.name in {".DS_Store", "Thumbs.db", "__pycache__"}:
            continue
        if linked(entry):
            raise ValueError(f"不能复制链接 {entry}")
        if entry.is_dir():
            for relative, child in files(entry).items():
                found[Path(entry.name) / relative] = child
        elif entry.is_file():
            found[Path(entry.name)] = entry
        else:
            raise ValueError(f"不是普通文件 {entry}")
    return found


def read_pack():
    if linked(SOURCE) or not SOURCE.is_dir():
        raise ValueError("请保留手册旁的 skills 文件夹")
    pack = {}
    for name in NAMES:
        source = SOURCE / name
        pack[name] = files(source)
        for filename in ("SKILL.md", *REQUIRED.get(name, ())):
            if Path(filename) not in pack[name]:
                raise ValueError(f"{name} 缺少 {filename}")
        text = (source / "SKILL.md").read_text(encoding="utf-8-sig")
        header, divider, body = text.partition("\n---\n")
        if not (header.startswith("---\n") and divider and body.strip()
                and f"name: {name}" in header.splitlines()
                and re.search(r"^description:[ \t]+\S", header, re.M)):
            raise ValueError(f"{name} 的文件头或正文不完整")
    return pack


def fingerprint(entries):
    return {key.as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for key, path in entries.items()}


def install_one(folder, source, state, update):
    desired = fingerprint(source)
    record = state / (folder.name + ".json")
    exists = folder.exists() or folder.is_symlink()
    if exists:
        if linked(folder) or not folder.is_dir():
            return "同名保留", "已有文件或链接，未改动"
        current = fingerprint(files(folder))
        if current == desired:
            return "已有一致", ""
        if not update or not record.is_file() or linked(record):
            return "同名保留", "没有更新指令或没有本工具的安装记录"
        if current != json.loads(record.read_text(encoding="utf-8")):
            return "同名保留", "本机文件有改动，未覆盖"
    # 在技能目录外备好完整副本，再切换。备份不会被当成另一个技能加载。
    staging = Path(tempfile.mkdtemp(prefix=folder.name+"-", dir=state))
    candidate = staging / "new"
    candidate.mkdir()
    for relative, path in source.items():
        target = candidate / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        with path.open("rb") as src, target.open("xb") as dest:
            shutil.copyfileobj(src, dest)
        shutil.copymode(path, target)
    if fingerprint(files(candidate)) != desired:
        raise OSError("复制后核对失败")
    manifest = staging / "install.json"
    manifest.write_text(json.dumps(desired, sort_keys=True), encoding="utf-8")
    backup = staging / "backup"
    if exists:
        if fingerprint(files(folder)) != current:
            return "同名保留", "更新期间文件变化，未覆盖"
        folder.rename(backup)
    try:
        if folder.exists() or folder.is_symlink():
            raise OSError("目标位置已被占用")
        candidate.rename(folder)
        try:
            if fingerprint(files(folder)) != desired:
                raise OSError("安装后核对失败")
            manifest.replace(record)
        except Exception:
            folder.rename(candidate)
            raise
    except Exception:
        if backup.exists() and not folder.exists() and not folder.is_symlink():
            backup.rename(folder)
        raise
    if exists:
        return "已更新", "旧版备份 " + str(backup)
    staging.rmdir()
    return "新增", ""


def archive_old_name(base, state, ready):
    """新版和调用方就绪后，只移走本工具安装且未经改动的旧版。"""
    old = base / "your-call"
    record = state / "your-call.json"
    if not old.exists() and not old.is_symlink():
        return True
    if not {"you-decide", "max"} <= ready:
        print("旧版保留  /your-call  请先核对 /you-decide 和 /max")
        return False
    if (linked(old) or not old.is_dir() or not record.is_file() or linked(record)
            or fingerprint(files(old)) != json.loads(record.read_text(encoding="utf-8"))):
        print("旧版保留  /your-call  无法确认是本工具安装且未改动的版本")
        return False
    backup = Path(tempfile.mkdtemp(prefix="your-call-", dir=state))
    old.rename(backup / "backup")
    try:
        record.rename(backup / record.name)
    except OSError:
        (backup / "backup").rename(old)
        raise
    print(f"更名备份  /your-call → /you-decide  {backup / 'backup'}")
    return True


def main():
    parser = argparse.ArgumentParser(description="安装 AI 入门包，保留手工改动")
    parser.add_argument("--skills-dir", type=Path, default=Path.home()/".factory"/"skills",
                        help="助手的个人技能目录，默认使用 Factory Droid")
    parser.add_argument("--update", action="store_true", help="只更新本工具安装且未改动的版本")
    args = parser.parse_args()
    try:
        pack = read_pack()
        base = args.skills_dir.expanduser().absolute()
        if base.name != "skills" or SOURCE.resolve() == base.resolve() or SOURCE.resolve() in base.resolve().parents:
            raise ValueError("请指定独立的个人 skills 目录")
        state = base.parent / ".ai-starter-kit"
        for path in (base.parent, base, state):
            path.mkdir(exist_ok=True)
            if linked(path):
                raise ValueError(f"{path} 是链接，未继续安装")
    except (OSError, ValueError) as error:
        print(f"未安装技能。{error}", file=sys.stderr)
        return 1

    print(f"个人技能目录 {base}")
    counts = {"新增": 0, "已更新": 0, "已有一致": 0, "同名保留": 0, "失败": 0}
    ready = set()
    for name, source in pack.items():
        try:
            status, note = install_one(base / name, source, state, args.update)
        except (OSError, ValueError) as error:
            status, note = "失败", str(error)
        counts[status] += 1
        if status in {"新增", "已更新", "已有一致"}:
            ready.add(name)
        print(f"{status}  /{name}  {note}".rstrip())
    try:
        if args.update and not archive_old_name(base, state, ready):
            counts["旧版保留"] = 1
    except (OSError, ValueError) as error:
        print(f"旧版备份失败  /your-call  {error}", file=sys.stderr)
        counts["失败"] += 1
    print("，".join(f"{tag} {count}" for tag, count in counts.items()))
    print("请在其他文件夹开新会话，检查技能是否已启用。")
    return 1 if counts["失败"] else 2 if counts["同名保留"] or counts.get("旧版保留") else 0


if __name__ == "__main__":
    sys.exit(main())
