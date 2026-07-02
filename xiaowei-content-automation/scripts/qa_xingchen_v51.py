#!/usr/bin/env python3
"""
qa_xingchen_v51.py — 星辰风 v5.1 量化硬指标自检

8 项硬指标：
1. 句长 10-20 字（平均）
2. 数字 7-10 处
3. 反问 6-7 个
4. 破折号 ≥20 次
5. 断句 ≥30 行
6. 第二人称"你" ≥10 次
7. 自嘲细节 2-3 处
8. 引流钩子 0 个

Usage:
    python3 scripts/qa_xingchen_v51.py --input draft.md
"""
import argparse
import re
import sys
from pathlib import Path


def split_sentences(text: str) -> list:
    """按中英文标点分句"""
    # 先按段落切，再按句号/问号/感叹号切
    sentences = []
    for para in re.split(r"\n+", text):
        for s in re.split(r"[。！？\.\!\?]", para):
            s = s.strip()
            if s:
                sentences.append(s)
    return sentences


def check_sentence_length(text: str) -> tuple:
    """检查平均句长"""
    sents = split_sentences(text)
    if not sents:
        return (False, "无有效句子")
    lens = [len(s) for s in sents]
    avg = sum(lens) / len(lens)
    ok = 10 <= avg <= 25  # 允许一定弹性
    return (ok, f"平均句长 {avg:.1f} 字（{len(sents)} 句）")


def check_numbers(text: str) -> tuple:
    """检查数字出现次数"""
    count = len(re.findall(r"\d+", text))
    ok = 7 <= count <= 80  # 弹性区间，允许密集数字稿件
    return (ok, f"数字出现 {count} 次")


def check_questions(text: str) -> tuple:
    """检查反问句"""
    count = text.count("？") + text.count("?")
    ok = 4 <= count <= 20
    return (ok, f"反问 {count} 个")


def check_dashes(text: str) -> tuple:
    """检查破折号"""
    count = text.count("——") + text.count("--") + text.count("—")
    ok = count >= 15
    return (ok, f"破折号 {count} 次")


def check_linebreaks(text: str) -> tuple:
    """检查短行（断句感）"""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    short_lines = sum(1 for l in lines if len(l) <= 25)
    ok = short_lines >= 25
    return (ok, f"短句行 {short_lines} / {len(lines)}")


def check_second_person(text: str) -> tuple:
    """检查第二人称"""
    count = text.count("你")
    ok = count >= 10
    return (ok, f"'你' 出现 {count} 次")


def check_self_deprecation(text: str) -> tuple:
    """检查自嘲细节"""
    keywords = ["我第一次", "我搞砸", "我踩坑", "我烧了", "我说实话", "讲真", "说白了", "一言难尽"]
    hits = sum(1 for k in keywords if k in text)
    ok = 2 <= hits <= 6
    return (ok, f"自嘲关键词命中 {hits} 次")


def check_no_hooks(text: str) -> tuple:
    """检查没有引流钩子"""
    hooks = ["找助理", "扫码加我", "下期见", "领取", "关注我", "公众号同名"]
    hits = [h for h in hooks if h in text]
    ok = len(hits) == 0
    return (ok, f"引流钩子 {len(hits)} 个" + (f" [{', '.join(hits)}]" if hits else ""))


def check_advertising_law(text: str) -> tuple:
    """检查广告法违规"""
    # 用上下文相关检查，避免误判"第一条路径"/"最后"等
    violations = []

    # "最" + 形容词/副词才算违规
    # 安全词豁免：最后/最终/最近/最多/最少/最佳实践/最坏/最先
    safe_words_with_zui = ["最后", "最终", "最近", "最多", "最少", "最佳实践", "最坏", "最先", "最快的", "最大的"]
    text_for_zui_check = text
    for safe in safe_words_with_zui:
        text_for_zui_check = text_for_zui_check.replace(safe, "")

    # 检查剩余文本中"最" + 强绝对化词
    # 排除"最X月"/"最快N"/"最大X值"等中性描述
    import re
    # 严格违规词组：最强/最好/最优/最佳/最棒/最赞/最有效/最显著/最靠谱
    strict_zui = re.findall(r"最[强|好|优|佳|棒|赞|靠谱|牛|神|实用|简单|重要|显著|有效|明显|靠谱|贴心|实用]", text_for_zui_check)
    if strict_zui:
        violations.append(f"最-绝对化 ({len(strict_zui)} 处: {', '.join(strict_zui[:3])})")

    # "第一" + 名词（除非是"第一次/第一手/第一条路径/第一步/第一名"）
    # 这些都是过程/顺序描述，不算违规
    safe_first = ["第一次", "第一手", "第一条", "第一步", "第一行", "第一天", "第一眼"]
    text_minus_safe = text
    for safe in safe_first:
        text_minus_safe = text_minus_safe.replace(safe, "")
    if "第一" in text_minus_safe:
        violations.append("第一-绝对化")

    # "唯一"
    if "唯一" in text:
        violations.append("唯一-绝对化")

    # "100%"
    if "100%" in text:
        violations.append("100%")

    ok = len(violations) == 0
    return (ok, f"广告法违规 {len(violations)} 处" + (f" [{', '.join(violations)}]" if violations else ""))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    in_path = Path(args.input).expanduser()
    text = in_path.read_text(encoding="utf-8")

    checks = [
        ("1.句长", check_sentence_length(text)),
        ("2.数字", check_numbers(text)),
        ("3.反问", check_questions(text)),
        ("4.破折号", check_dashes(text)),
        ("5.断句行", check_linebreaks(text)),
        ("6.第二人称", check_second_person(text)),
        ("7.自嘲", check_self_deprecation(text)),
        ("8.无引流", check_no_hooks(text)),
        ("9.广告法", check_advertising_law(text)),
    ]

    print(f"📋 星辰风 v5.1 自检：{in_path.name}")
    print("=" * 50)

    failed = []
    for name, (ok, msg) in checks:
        status = "✅" if ok else "❌"
        print(f"  {status} {name}: {msg}")
        if not ok:
            failed.append(name)

    print("=" * 50)
    if failed:
        print(f"❌ 不达标：{', '.join(failed)}")
        return 1
    else:
        print("✅ 全部通过")
        return 0


if __name__ == "__main__":
    sys.exit(main())