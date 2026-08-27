#!/usr/bin/env python3
"""WorkBuddy 皮肤脚手架：从内置模板生成一个新的主题项目。

用法：
    python3 scaffold_theme.py \
        --slug chiikawa \
        --display-name "Chiikawa" \
        [--prefix chiikawa] \
        [--color-primary "#FF6B8A"] \
        [--color-accent "#FFD54A"] \
        [--color-ink "#1A1613"] \
        [--assets-dir /path/to/pngs] \
        [--output /path/to/output]

生成 <output>/ 目录，包含完整的 scripts/ + theme/ + install.sh 等，
用户只需把透明 PNG 放进 theme/ 再跑 ./install.sh 即可。
"""
import argparse
import os
import re
import shutil
import sys
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "assets" / "template"

# 文本文件后缀：这些文件里的占位符会被替换
TEXT_SUFFIXES = {".sh", ".json", ".mjs", ".js", ".css", ".md", ".gitignore", ""}

# 素材 slot 名（替换 slug 后的最终文件名）→ 用途说明
SLOTS = {
    "{slug}-logo.png": "侧边栏左上角 logo（替代 WorkBuddy 原 logo）",
    "friends-row.png": "首页输入框下方一字排开的角色组",
    "home-empty-illustration.png": "首页主视觉（可保留背景的场景图）",
    "home-composer-decoration.png": "输入框右上角装饰贴图",
    "thinking-pig.png": "思考/等待态装饰（名字含 pig，可放任意思考装饰图）",
    "boing-{slug}.png": "AI 澄清态装饰",
    "settings-decoration.png": "设置/用户菜单装饰",
    "task-complete-celebration.png": "任务完成庆祝弹图",
    "session-loading.png": "会话生成中指示器（小图）",
    "gift-{slug}.png": "准备中界面装饰（替代原机器猫）",
}

# 核心颜色 → 命令行参数名。这些替换 skin.css 里对应变量的 HEX 值。
COLOR_TOKENS = [
    ("--shin-red", "color_primary", "#E23434", "主色（顶栏/按钮）"),
    ("--shin-red-hover", "color_primary_hover", "#C42020", "主色 hover"),
    ("--shin-red-active", "color_primary_active", "#A61818", "主色 active"),
    ("--shin-yellow", "color_accent", "#FFD54A", "强调色/高亮（黄）"),
    ("--shin-ink", "color_ink", "#1A1613", "描边色（黑）"),
]


def replace_tokens(content: str, slug: str, slug_title: str, prefix: str, display: str, colors: dict) -> str:
    """替换文本占位符。顺序很重要：先长词/大写，再短词/小写，最后前缀。"""
    # 1. 颜色值（在变量名还没被改掉之前替换，此时变量名是 --shin-xxx）
    for var_name, arg_name, default_hex, _desc in COLOR_TOKENS:
        new_hex = colors.get(arg_name)
        if not new_hex:
            continue
        # 精确匹配 "变量名: HEX;" 里的 HEX，避免误伤别处同值
        content = re.sub(
            rf"({re.escape(var_name)}\s*:\s*)#[0-9A-Fa-f]{{3,8}}",
            rf"\g<1>{new_hex}",
            content,
        )
    # 2. 主题名 / slug
    content = content.replace("Crayon Shin-chan", display)
    content = content.replace("Shinchan", slug_title)
    content = content.replace("shinchan", slug)
    # 3. CSS 变量前缀（shin- -> prefix-）
    content = content.replace("shin-", f"{prefix}-")
    return content


def rename_slug_files(root: Path, slug: str):
    """把文件名里含 shinchan 的改成 slug（如 shinchan-skin.css -> chiikawa-skin.css）。"""
    for p in sorted(root.rglob("*"), key=lambda x: len(x.parts), reverse=True):
        if "shinchan" in p.name:
            new_name = p.name.replace("shinchan", slug)
            p.rename(p.with_name(new_name))


def copy_assets(assets_dir: Path, theme_dir: Path, slug: str):
    """从用户素材目录拷贝已按 slot 名命名的 PNG 到 theme/。"""
    if not assets_dir:
        return [], []
    copied, missing = [], []
    for slot, desc in SLOTS.items():
        name = slot.replace("{slug}", slug)
        src = assets_dir / name
        if src.is_file():
            shutil.copy2(src, theme_dir / name)
            copied.append(name)
        else:
            missing.append(name)
    return copied, missing


def main() -> int:
    parser = argparse.ArgumentParser(description="WorkBuddy 皮肤脚手架")
    parser.add_argument("--slug", required=True, help="主题 slug（小写连字符，如 chiikawa）")
    parser.add_argument("--display-name", required=True, help="显示名（如 Chiikawa / 蜡笔小新）")
    parser.add_argument("--prefix", default=None, help="CSS 变量前缀，默认 = slug")
    parser.add_argument("--output", default=None, help="输出目录，默认 {slug}-theme")
    parser.add_argument("--assets-dir", default=None, help="用户素材目录（透明 PNG 按 slot 名命名）")
    for _var, arg_name, default_hex, desc in COLOR_TOKENS:
        parser.add_argument(f"--{arg_name.replace('_', '-')}", default=None, help=f"{desc}（默认 {default_hex}）")

    args = parser.parse_args()
    slug = args.slug.strip().lower().replace(" ", "-")
    if not slug or not re.match(r"^[a-z0-9][a-z0-9-]*$", slug):
        print(f"错误：--slug 必须是合法的小写标识符，收到：{args.slug!r}", file=sys.stderr)
        return 1
    slug_title = slug[0].upper() + slug[1:]
    prefix = (args.prefix or slug).strip().lower()
    display = args.display_name.strip()
    output = Path(args.output or f"{slug}-theme").resolve()

    if not TEMPLATE_DIR.is_dir():
        print(f"错误：模板目录不存在 {TEMPLATE_DIR}", file=sys.stderr)
        return 1
    if output.exists():
        print(f"错误：输出目录已存在 {output}", file=sys.stderr)
        return 1

    colors = {
        "color_primary": args.color_primary,
        "color_primary_hover": args.color_primary_hover,
        "color_primary_active": args.color_primary_active,
        "color_accent": args.color_accent,
        "color_ink": args.color_ink,
    }

    # 1. 拷贝模板
    shutil.copytree(TEMPLATE_DIR, output)

    # 2. 替换文本占位符
    for p in output.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix not in TEXT_SUFFIXES:
            continue
        try:
            content = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        new_content = replace_tokens(content, slug, slug_title, prefix, display, colors)
        if new_content != content:
            p.write_text(new_content, encoding="utf-8")

    # 3. 重命名带 slug 的文件
    rename_slug_files(output, slug)

    # 4. 拷贝素材
    theme_dir = output / "theme"
    theme_dir.mkdir(exist_ok=True)
    assets_dir = Path(args.assets_dir).resolve() if args.assets_dir else None
    copied, missing = copy_assets(assets_dir, theme_dir, slug)

    # 5. 打印结果
    print(f"✓ 已生成主题项目：{output}")
    print(f"  slug          : {slug}")
    print(f"  CSS 变量前缀  : --{prefix}-*")
    print(f"  显示名        : {display}")
    print()
    print("  素材 slot 清单（把透明 PNG 按这些名字放进 theme/）：")
    for slot, desc in SLOTS.items():
        name = slot.replace("{slug}", slug)
        status = "✓" if (theme_dir / name).exists() else "·"
        print(f"    {status} {name:<34} {desc}")
    if copied:
        print(f"\n  已拷贝 {len(copied)} 个素材：{', '.join(copied)}")
    if missing:
        print(f"  缺失 {len(missing)} 个素材（皮肤仍可安装，只是少这些装饰）：")
        for m in missing:
            print(f"    - {m}")
    print()
    print("  下一步：")
    print(f"    cd {output} && ./install.sh")
    print("  然后 Cmd+Q 完全退出 WorkBuddy 重开。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
