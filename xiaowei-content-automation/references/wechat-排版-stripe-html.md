# 公众号排版 stripe HTML 内联样式规范

> 来源：`md2wechat` 主题方案（已实测，2026-04-14 确认）
> 流程：MD 源文件 → HTML 内联样式 → 浏览器全选复制 → 公众号后台粘贴

## 主题选项

| 主题 | 色系 | 适用 |
|------|------|------|
| `ocean-calm` | 深海蓝/专业 | B 端/技术/严肃 |
| `autumn-warm` | 暖橙/文艺 | 生活方式/故事 |
| `spring-fresh` | 清新绿/自然 | 环保/健康/产品 |

**京中纳米默认**：`ocean-calm`（专业感）

## 排版硬规则

1. **所有样式 inline**，无外部 CSS
2. **每个 `<p>` 显式声明 color**，避免被微信默认色覆盖
3. **卡片式布局**，不是流式段落
4. **max-width: 800px**，居中
5. **段落间距** 16-24px，行高 1.7-1.8

## HTML 模板骨架

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>标题</title>
</head>
<body style="margin:0;padding:0;background:#fafafa;">
<div style="max-width:800px;margin:0 auto;padding:40px 20px;background:#ffffff;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB',sans-serif;">

  <!-- 标题 -->
  <h1 style="font-size:28px;font-weight:700;color:#1a1a1a;line-height:1.4;margin:0 0 24px;text-align:center;">
    主标题
  </h1>

  <!-- 副标题/导语 -->
  <p style="font-size:16px;color:#666;line-height:1.7;margin:0 0 32px;text-align:center;font-style:italic;">
    一句话导语
  </p>

  <!-- 正文卡片 1 -->
  <div style="background:#f5f7fa;border-left:4px solid #002FA7;padding:20px 24px;margin:24px 0;border-radius:4px;">
    <p style="font-size:17px;color:#1a1a1a;line-height:1.8;margin:0;">
      正文内容……
    </p>
  </div>

  <!-- 更多正文卡片 ... -->

  <!-- 结尾 CTA -->
  <div style="text-align:center;margin:48px 0 24px;padding:24px;background:#fafafa;border-radius:8px;">
    <p style="font-size:16px;color:#002FA7;margin:0 0 12px;font-weight:600;">
      👇 评论区聊聊
    </p>
    <p style="font-size:14px;color:#666;margin:0;">
      你觉得 AI 工具对小公司最值的是什么？
    </p>
  </div>

</div>
</body>
</html>
```

## 关键 CSS 类（手动复制）

| 元素 | 样式 |
|------|------|
| H1 | 28px, weight 700, color #1a1a1a, 居中 |
| H2 | 22px, weight 600, color #002FA7, 左对齐 |
| H3 | 18px, weight 600, color #333 |
| 正文 p | 17px, color #1a1a1a, line-height 1.8 |
| 引用 blockquote | 16px, italic, color #555, left border 3px #002FA7 |
| 代码 inline | background #f5f5f5, padding 2-4px, border-radius 3px |
| 强调 strong | color #002FA7, weight 700 |
| 卡片 | background #f5f7fa, padding 20-24px, border-left 4px #002FA7 |

## 排版 Checklist

- [ ] 所有 `color` inline
- [ ] 没有外部 CSS
- [ ] max-width 800px
- [ ] 标题字号 ≥28px
- [ ] 正文字号 ≥16px
- [ ] 行高 1.7-1.8
- [ ] 段落间距 16-24px
- [ ] 至少 1 个卡片式区块
- [ ] 结尾有 CTA

## 验证流程

1. HTML 落盘到 `~/AI项目/content-automation/drafts/<日期>/<标题>.html`
2. `open -a "Google Chrome" <html-path>`
3. Cmd+A → Cmd+C
4. 公众号后台粘贴
5. 截图保存到 `examples/wechat-preview-screenshots/`

## 已知坑

- ❌ `<style>` 标签会被微信过滤
- ❌ 外部图片会被压缩，建议先传到公众号素材库
- ❌ SVG 不支持，必须转 PNG
- ✅ emoji 在标题里可显示