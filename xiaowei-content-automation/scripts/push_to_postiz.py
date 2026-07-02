#!/usr/bin/env python3
"""
push_to_postiz.py — 生成 Postiz queue JSON

Usage:
    python3 scripts/push_to_postiz.py --date 2026-07-02 --drafts-dir ~/AI项目/content-automation/drafts/2026-07-02
"""
import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path


def build_queue(date: str, drafts_dir: Path) -> dict:
    """根据 drafts 目录构建 Postiz queue"""
    tasks = []
    task_id = 1

    for f in sorted(drafts_dir.iterdir()):
        if not f.is_file():
            continue

        if f.suffix == ".md" and "wechat" in f.stem.lower():
            # 公众号任务：当日 20:00
            tasks.append({
                "id": f"wechat-{task_id:03d}",
                "platform": "wechat",
                "title": f.stem.replace("wechat-", ""),
                "source_md": str(f),
                "source_html": str(f.with_suffix(".html")),
                "scheduled_at": f"{date}T20:00:00+08:00",
                "status": "pending",
            })
            task_id += 1
        elif f.suffix == ".md" and "zhihu" in f.stem.lower():
            # 知乎任务：次日 10:00
            next_day = (datetime.strptime(date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
            tasks.append({
                "id": f"zhihu-{task_id:03d}",
                "platform": "zhihu",
                "title": f.stem.replace("zhihu-", ""),
                "source_md": str(f),
                "scheduled_at": f"{next_day}T10:00:00+08:00",
                "status": "pending",
            })
            task_id += 1

    return {
        "queue_date": date,
        "generated_at": datetime.now().isoformat(),
        "tasks": tasks,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True)
    parser.add_argument("--drafts-dir", required=True)
    parser.add_argument("--output", default=None, help="输出 JSON 路径（默认 ~/AI项目/postiz/queue/<date>.json）")
    args = parser.parse_args()

    drafts_dir = Path(args.drafts_dir).expanduser()
    if not drafts_dir.exists():
        print(f"❌ Drafts dir not found: {drafts_dir}")
        return 1

    queue = build_queue(args.date, drafts_dir)

    output = args.output or f"~/AI项目/postiz/queue/{args.date}.json"
    out_path = Path(output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(queue, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"✅ Queue saved: {out_path}")
    print(f"   Tasks: {len(queue['tasks'])}")
    for t in queue["tasks"]:
        print(f"     - {t['id']}: {t['title']} @ {t['scheduled_at']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())