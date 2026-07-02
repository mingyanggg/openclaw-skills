#!/usr/bin/env python3
"""
fetch_topics.py — 从多信源抓取选题候选

Usage:
    python3 scripts/fetch_topics.py --date 2026-07-02 --output ~/AI项目/content-automation/daily/2026-07-02/candidates.json

信源策略：见 references/topic-source-strategy.md
"""
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def fetch_jingzhong_sources() -> list:
    """A 类：京中纳米行业信源（占位，需要 Tavily/RSS 接入）"""
    # TODO: 接入 Tavily API 抓取纳米材料行业新闻
    # 当前 MVP 阶段返回 1 个占位
    return [
        {
            "id": "jz-001",
            "category": "京中纳米",
            "title": "纳米银 vs 传统抗菌：成本/效果/合规的三方对比",
            "source_url": "https://example.com/nano-silver-comparison",
            "summary": "对比纳米银与传统抗生素/季铵盐类抗菌剂的成本、效果、安全性差异",
            "relevance_score": 0.85,
            "platform_fit": ["公众号", "知乎"],
        }
    ]


def fetch_ai_sources() -> list:
    """B 类：AI 工具信源"""
    return [
        {
            "id": "ai-001",
            "category": "AI 工具",
            "title": "1 人公司用 AI agent 替代 5 人团队的实战清单",
            "source_url": "https://twitter.com/ai_kol",
            "summary": "那哥自己用 AI 替代运营/客服/销售的真实工作流",
            "relevance_score": 0.92,
            "platform_fit": ["公众号", "知乎"],
        }
    ]


def fetch_oneperson_sources() -> list:
    """C 类：一人公司经验信源"""
    return [
        {
            "id": "op-001",
            "category": "一人公司",
            "title": "AI 时代一人公司年入千万的 4 条路径",
            "source_url": "https://example.com/1person-company-1m",
            "summary": "国内 AI2B 课程/海外 AI 代理/咨询服务/纯 SaaS 4 条路径对比",
            "relevance_score": 0.88,
            "platform_fit": ["公众号", "知乎"],
        }
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True, help="日期 YYYY-MM-DD")
    parser.add_argument("--output", required=True, help="输出 JSON 路径")
    args = parser.parse_args()

    candidates = []
    candidates.extend(fetch_jingzhong_sources())
    candidates.extend(fetch_ai_sources())
    candidates.extend(fetch_oneperson_sources())

    # 按 score 降序
    candidates.sort(key=lambda x: x["relevance_score"], reverse=True)

    output = {
        "date": args.date,
        "generated_at": datetime.now().isoformat(),
        "total": len(candidates),
        "candidates": candidates,
    }

    out_path = Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"✅ Saved {len(candidates)} candidates to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())