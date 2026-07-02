#!/usr/bin/env python3
"""
render_daily_report.py — 渲染选题日报 Markdown

Usage:
    python3 scripts/render_daily_report.py --date 2026-07-02 --output ~/Library/Mobile\\ Documents/iCloud~md~obsidian/Documents/iCloud/99-收件箱/选题/2026-07-02-选题日报.md
"""
import argparse
import json
import os
import sys
from pathlib import Path
from datetime import datetime


def render_md(data: dict) -> str:
    """渲染 Markdown 日报"""
    lines = []
    lines.append(f"# 选题日报 · {data['date']}")
    lines.append("")
    lines.append(f"> 生成时间：{data['generated_at']}")
    lines.append(f"> 共 {data['total']} 个候选，已选 Top {len(data['top'])}")
    lines.append("")
    lines.append("---")
    lines.append("")

    for i, c in enumerate(data["top"], 1):
        lines.append(f"## 选题 {i}：{c['title']}")
        lines.append("")
        lines.append(f"- **类别**：{c['category']}")
        lines.append(f"- **得分**：{c['score']}（时效{c['score_breakdown']['current_validity']:.2f} × 平台{c['score_breakdown']['platform_fit']:.2f} × 素材{c['score_breakdown']['material_available']:.2f} × 长期{c['score_breakdown']['long_term_value']:.2f}）")
        lines.append(f"- **平台适配**：{', '.join(c['platform_fit'])}")
        lines.append(f"- **信源**：{c['source_url']}")
        lines.append(f"- **摘要**：{c['summary']}")
        lines.append("")
        lines.append("**回复**：`选题X` 或 `选题X, 选题Y` 即可触发生产")
        lines.append("")
        lines.append("---")
        lines.append("")

    lines.append("## 跳过操作")
    lines.append("")
    lines.append("回复 `全部跳过` 今日不出稿。")
    lines.append("")
    lines.append("## 本周累计")
    lines.append("")
    lines.append("（自动统计：本周已确认 N 个选题，已发布 M 篇）")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True)
    parser.add_argument("--candidates", required=True, help="candidates JSON 路径")
    parser.add_argument("--output", required=True, help="输出 Markdown 路径")
    args = parser.parse_args()

    cand_path = Path(args.candidates).expanduser()
    data = json.loads(cand_path.read_text(encoding="utf-8"))

    md = render_md(data)
    out_path = Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf-8")

    print(f"✅ Daily report saved: {out_path}")
    print(f"   Length: {len(md)} chars, {len(data['top'])} topics")
    return 0


if __name__ == "__main__":
    sys.exit(main())