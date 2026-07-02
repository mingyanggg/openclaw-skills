#!/usr/bin/env python3
"""
md2zhihu.py — MD 源文件 → 知乎适配格式

知乎规则：
- 不用 ## 标题，用 **加粗**
- 段落紧密
- 字数控制在 800-1500

Usage:
    python3 scripts/md2zhihu.py --input draft.md --output zhihu-draft.md --max-chars 1500
"""
import argparse
import re
import sys
from pathlib import Path


def md_to_zhihu(md: str, max_chars: int = 1500) -> str:
    """将 MD 转换为知乎友好格式"""
    text_lines = []

    lines = md.split("\n")
    for line in lines:
        s = line.strip()
        # 跳过 H1（知乎不渲染）
        if s.startswith("# "):
            continue
        # H2 → 加粗
        if s.startswith("## "):
            text_lines.append(f"**{s[3:]}**")
            text_lines.append("")
            continue
        # H3 → 加粗
        if s.startswith("### "):
            text_lines.append(f"**{s[4:]}**")
            text_lines.append("")
            continue
        # 空行
        if not s:
            text_lines.append("")
            continue
        # 列表
        if re.match(r"^[\-\*] ", s):
            text_lines.append(s)
            continue
        # 普通段落
        text_lines.append(s)

    result = "\n".join(text_lines)

    # 字数控制：超过 max_chars 时截断到最后一个完整段落
    if len(result) > max_chars:
        truncated = result[:max_chars]
        last_para = truncated.rfind("\n\n")
        if last_para > 0:
            truncated = truncated[:last_para]
        result = truncated + "\n\n（受字数限制，未完待续…）"

    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-chars", type=int, default=1500)
    args = parser.parse_args()

    in_path = Path(args.input).expanduser()
    md = in_path.read_text(encoding="utf-8")

    zhihu = md_to_zhihu(md, args.max_chars)

    out_path = Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(zhihu, encoding="utf-8")

    print(f"✅ Zhihu version saved: {out_path}")
    print(f"   Length: {len(zhihu)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())