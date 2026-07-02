#!/usr/bin/env python3
"""
md2wechat_stripe.py — MD 源文件 → 公众号内联样式 HTML

主题：ocean-calm（深海蓝/专业）
流程：MD 源文件 → HTML 内联样式 → 浏览器全选复制 → 公众号后台粘贴

Usage:
    python3 scripts/md2wechat_stripe.py --input draft.md --output draft.html --title "标题" --theme ocean-calm
"""
import argparse
import re
import sys
from pathlib import Path


THEMES = {
    "ocean-calm": {"primary": "#002FA7", "bg": "#fafafa", "card": "#f5f7fa"},
    "autumn-warm": {"primary": "#C75B12", "bg": "#fdf6ec", "card": "#f9ede0"},
    "spring-fresh": {"primary": "#2E7D32", "bg": "#f1f8e9", "card": "#e8f5e9"},
}


def md_to_html(md: str, title: str, theme: str = "ocean-calm") -> str:
    """将 Markdown 转换为公众号内联样式 HTML"""
    t = THEMES.get(theme, THEMES["ocean-calm"])

    # 简单 MD 解析
    html_body = []

    lines = md.split("\n")
    in_para = False
    in_code = False
    code_buf = []

    for line in lines:
        # 代码块
        if line.strip().startswith("```"):
            if in_code:
                html_body.append(
                    f'<pre style="background:#1a1a1a;color:#e0e0e0;padding:16px;border-radius:4px;overflow-x:auto;margin:16px 0;font-family:Menlo,Consolas,monospace;font-size:14px;line-height:1.6;">'
                    f'<code>{"<br>".join(code_buf)}</code></pre>'
                )
                code_buf = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_buf.append(line.replace("<", "&lt;").replace(">", "&gt;"))
            continue

        # H1 (跳过，因 title 已单独渲染)
        if line.startswith("# "):
            if in_para:
                html_body.append("</p>")
                in_para = False
            continue

        # H2
        if line.startswith("## "):
            if in_para:
                html_body.append("</p>")
                in_para = False
            text = line[3:].strip()
            html_body.append(
                f'<h2 style="font-size:22px;font-weight:600;color:{t["primary"]};line-height:1.5;margin:32px 0 16px;border-left:4px solid {t["primary"]};padding-left:12px;">'
                f'{text}</h2>'
            )
            continue

        # H3
        if line.startswith("### "):
            if in_para:
                html_body.append("</p>")
                in_para = False
            text = line[4:].strip()
            html_body.append(
                f'<h3 style="font-size:18px;font-weight:600;color:#333;line-height:1.5;margin:24px 0 12px;">'
                f'{text}</h3>'
            )
            continue

        # 空行
        if not line.strip():
            if in_para:
                html_body.append("</p>")
                in_para = False
            continue

        # 列表
        if re.match(r"^[\-\*] ", line):
            if in_para:
                html_body.append("</p>")
                in_para = False
            text = line[2:].strip()
            html_body.append(
                f'<div style="font-size:17px;color:#1a1a1a;line-height:1.8;margin:8px 0;padding-left:24px;position:relative;">'
                f'<span style="position:absolute;left:8px;color:{t["primary"]};font-weight:700;">•</span>'
                f'{inline_format(text)}</div>'
            )
            continue

        # 普通段落
        if not in_para:
            html_body.append('<p style="font-size:17px;color:#1a1a1a;line-height:1.8;margin:16px 0;">')
            in_para = True
        else:
            html_body.append("<br>")
        html_body.append(inline_format(line.strip()))

    if in_para:
        html_body.append("</p>")

    body_html = "\n".join(html_body)

    # 整页包装
    full = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>{title}</title>
</head>
<body style="margin:0;padding:0;background:{t["bg"]};">
<div style="max-width:800px;margin:0 auto;padding:40px 24px;background:#ffffff;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB',sans-serif;">

  <h1 style="font-size:28px;font-weight:700;color:#1a1a1a;line-height:1.4;margin:0 0 24px;text-align:center;">
    {title}
  </h1>

  {body_html}

  <div style="text-align:center;margin:48px 0 24px;padding:24px;background:{t["card"]};border-radius:8px;">
    <p style="font-size:16px;color:{t["primary"]};margin:0 0 12px;font-weight:600;">
      👇 评论区聊聊
    </p>
    <p style="font-size:14px;color:#666;margin:0;">
      看完你最大的感触是什么？
    </p>
  </div>

</div>
</body>
</html>"""

    return full


def inline_format(text: str) -> str:
    """inline 格式：粗体、斜体、链接"""
    # 粗体
    text = re.sub(r"\*\*(.+?)\*\*", r'<strong style="color:#002FA7;font-weight:700;">\1</strong>', text)
    # 斜体
    text = re.sub(r"\*(.+?)\*", r'<em>\1</em>', text)
    # 行内代码
    text = re.sub(r"`(.+?)`", r'<code style="background:#f5f5f5;padding:2px 6px;border-radius:3px;font-family:Menlo,Consolas,monospace;font-size:14px;">\1</code>', text)
    return text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--theme", default="ocean-calm", choices=list(THEMES.keys()))
    args = parser.parse_args()

    in_path = Path(args.input).expanduser()
    md = in_path.read_text(encoding="utf-8")

    html = md_to_html(md, args.title, args.theme)

    out_path = Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")

    print(f"✅ HTML saved: {out_path}")
    print(f"   Length: {len(html)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())