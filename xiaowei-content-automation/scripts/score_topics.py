#!/usr/bin/env python3
"""
score_topics.py — 给选题打分（基于四维公式）

公式：
  score = 0.3 * 当前有效性
        + 0.3 * 平台适配
        + 0.2 * 素材可得性
        + 0.2 * 长期价值

Usage:
    python3 scripts/score_topics.py --input ~/AI项目/content-automation/daily/2026-07-02/candidates.json --top 8
"""
import argparse
import json
import sys
from pathlib import Path


def score_topic(c: dict) -> dict:
    """给单个选题打分"""
    platform_fit_score = 1.0 if "公众号" in c["platform_fit"] and "知乎" in c["platform_fit"] else 0.5

    # 当前有效性：基于时效性（30 天内得分高）
    current_validity = c.get("relevance_score", 0.5)

    # 素材可得性：基于是否那哥能讲第一手经验
    material_available = 0.9 if c["category"] in ["京中纳米", "一人公司"] else 0.6

    # 长期价值：方法论/合集/可复用 = 高
    long_term_value = 0.85 if "AI" in c["title"] or "一人公司" in c["title"] else 0.7

    final_score = (
        0.3 * current_validity
        + 0.3 * platform_fit_score
        + 0.2 * material_available
        + 0.2 * long_term_value
    )

    c["score"] = round(final_score, 3)
    c["score_breakdown"] = {
        "current_validity": current_validity,
        "platform_fit": platform_fit_score,
        "material_available": material_available,
        "long_term_value": long_term_value,
    }
    return c


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="candidates JSON 路径")
    parser.add_argument("--top", type=int, default=8, help="取 Top N")
    args = parser.parse_args()

    in_path = Path(args.input).expanduser()
    data = json.loads(in_path.read_text(encoding="utf-8"))

    scored = [score_topic(c) for c in data["candidates"]]
    scored.sort(key=lambda x: x["score"], reverse=True)
    top = scored[: args.top]

    data["scored"] = scored
    data["top"] = top
    in_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"✅ Scored {len(scored)} candidates, Top {len(top)} selected")
    for i, c in enumerate(top, 1):
        print(f"  {i}. [{c['score']}] {c['title']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())