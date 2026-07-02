---
name: xiaowei-content-automation
description: 1 人 / 小微企业内容自媒体自动化生产+分发 Skill。每日选题日报推送→那哥确认→公众号+知乎文章生产→自动分发到 Postiz 队列。一周 3+3 篇,星辰风 v5.1,跨主题(纳米/AI/一人公司)。
---

# 小微企业内容自媒体自动化 Skill

> 服务于 1 人公司 / 100 人以内小微企业，公众号 + 知乎双平台周内容自动化生产与分发。

## 1. What To Produce

本 skill 产出 5 类内容：

| # | 输出 | 触发 | 格式 | 默认落点 |
|---|------|------|------|---------|
| 1 | **选题日报** | 每日 8:00 cron | Markdown + JSON | Obsidian `99-收件箱/选题/YYYY-MM-DD-选题日报.md` + Telegram 推送 |
| 2 | **公众号草稿** | 那哥在日报中确认选题（回复 "选题X, 选题Y"） | MD 源文件 + HTML 排版 | Obsidian `05-发布内容/公众号/YYYY-MM-DD-标题.md` |
| 3 | **知乎草稿** | 同一选题可同时分发 | MD | Obsidian `05-发布内容/知乎/YYYY-MM-DD-标题.md` |
| 4 | **分发队列** | 文章完成后自动生成 | JSON | `~/AI项目/postiz/queue/YYYY-MM-DD.json` |
| 5 | **周报** | 每周日 20:00 | MD | Telegram 推送 + Obsidian `06-日记/` |

### 选题候选特征
- **数量**：每日 5-10 个候选
- **方向**：跨主题（京中纳米 / AI 工具 / 一人公司）
- **质量**：每个候选必须包含"为什么这个选题现在有效"+ 1-2 个信源链接
- **风格**：星辰风 v5.1（C 版 + 对话感，量化的硬指标见 `references/style-xingchen-v51.md`）

## 2. What NOT To Produce

- **短视频 / 视频号 / 抖音**：留接口，MVP 不做。视频相关请用 `xiaoyunque-video-prompt` 或 `seedance` 链路。
- **小红书图文**：已有独立 skill `guizang-social-card-skill`，不重复实现。
- **销售转化 / 客服 / 私域运营**：明确超出范围，请用对应的 B 端 skill。
- **视觉素材**：除非文章正文需要，复用现有 `guizang-social-card-skill` 或 `gurenzi-tupian-pipeline`。
- **评论区运营 / 私信回复**：超出本 skill 范围。
- **付费广告投放**：明确不做。

## 3. Core Principle

1. **需求导向**：所有选题从那哥当前业务/兴趣出发，不空想。
2. **一天一稿，不多不少**：稳定节奏胜过突击爆发。
3. **质量优先于数量**：宁可一周 3 篇爆款，不要 7 篇水文。
4. **闭环可验证**：每个产出都有"看得见的证据"（文件 + 截图 + Postiz 记录）。
5. **失败就记录**：每个踩过的坑必须写进 `references/failure-cases.md`。

## 4. Required References

读这些文件以确保正确执行：

- `references/style-xingchen-v51.md` — 星辰风 v5.1 量化硬指标（必读，影响文笔质量）
- `references/topic-source-strategy.md` — 选题信源策略（哪些 RSS/竞品/关键词值得监控）
- `references/wechat-排版-stripe-html.md` — 公众号排版 stripe HTML 内联样式规范
- `references/zhihu-发布-规范.md` — 知乎答案发布时的字数/格式/导流规范
- `references/postiz-调度-SOP.md` — Postiz 队列生成与定时发布 SOP
- `references/anti-patterns.md` — 24 条内容生产反面案例（自检用）
- `references/failure-cases.md` — 失败案例活账本

## 5. Workflow Steps

### Step 0: 启动检查（每日 8:00 cron 触发）

**Entry**: 每日 08:00 + 时区 Asia/Shanghai
**Action**:
1. 读 `references/topic-source-strategy.md` 确认信源健康
2. 检查上次失败的 cron 任务（如有，连续失败 3 次发 Telegram 告警）
3. 进入 Step 1

**Exit**: 全部检查通过，无系统异常

### Step 1: 抓取信源 + 生成选题候选

**Entry**: Step 0 exit
**Action**:
1. 调用 `scripts/fetch_topics.py` 抓取 5-10 个候选选题
2. 调用 `scripts/score_topics.py` 给每个候选打分（基于"当前有效性"+"目标平台适配度"+"素材可得性"）
3. 取 Top 5-8，按分数排序

**Exit**: 选题候选 JSON 落盘到 `~/AI项目/content-automation/daily/<日期>/candidates.json`

### Step 2: 生成选题日报 + 推送

**Entry**: Step 1 exit
**Action**:
1. 调用 `scripts/render_daily_report.py` 渲染 Markdown 格式日报
2. 落盘到 Obsidian `99-收件箱/选题/`
3. Telegram 推送（带可选快捷按钮：选题1 / 选题2 / 全部跳过）

**Exit**: 那哥看到 Telegram 推送 + Obsidian 文件存在

### Step 3: 那哥确认选题（Telegram 回复）

**Entry**: 那哥回复 "选题X" 或 "选题X, 选题Y"
**Action**:
1. 解析 Telegram 回复
2. 写入选题确认文件 `~/AI项目/content-automation/confirmed/<日期>.json`
3. 自动触发 Step 4

**Exit**: confirmed JSON 存在，至少 1 个选题被确认

### Step 4: 生产文章（spawn naming-writes）

**Entry**: confirmed JSON 存在
**Action**:
1. spawn `naming-writes` agent，每个选题并行生产 1 篇文章
2. prompt 必须强制包含 v5.1 量化硬指标（句长/数字/反问/破折号/断句/对话感 10+/自嘲 2-3）
3. 自查通过 anti-patterns 自检
4. 落盘到 `~/AI项目/content-automation/drafts/<日期>/<标题>.md`

**Exit**: 每个确认选题都有 MD 草稿文件

### Step 5: 转 HTML 排版 + 知乎适配

**Entry**: Step 4 exit
**Action**:
1. 公众号稿：调用 `scripts/md2wechat_stripe.py` 生成内联样式 HTML
2. 知乎稿：调用 `scripts/md2zhihu.py` 做适配（去掉 ## 标题,改成加粗；字数控制在 800-1500）
3. 落盘到 Obsidian `05-发布内容/公众号/` 和 `05-发布内容/知乎/`

**Exit**: MD + HTML 文件双落盘

### Step 6: 入 Postiz 队列

**Entry**: Step 5 exit
**Action**:
1. 调用 `scripts/push_to_postiz.py` 生成 Postiz queue JSON
2. 默认排程：当日 20:00 公众号 + 次日 10:00 知乎
3. 落盘到 `~/AI项目/postiz/queue/<日期>.json`

**Exit**: Postiz UI 出现 pending 任务

### Step 7: 那哥验收 + 周报

**Entry**: Step 6 exit（或周日 20:00 cron）
**Action**:
1. 那哥在 Postiz 上点 "Approve" 确认发布
2. 周日自动汇总本周产出，生成周报，推送 Telegram

**Exit**: 文章已发布 + 周报已发送

## 6. Non-Negotiables

1. **不写水文**：每篇必须过 v5.1 量化硬指标，否则打回重写。
2. **不复用选题**：同一选题 30 天内不重复使用。
3. **不擅自发布**：那哥没在 Telegram 回复确认前，不进入生产队列。
4. **不删除失败案例**：踩过的坑必须写进 `references/failure-cases.md`，不掩盖。
5. **不跳 Step**：任何步骤失败立即停，等那哥人工干预，不继续往下走。
6. **广告法铁律**：B 端内容不允许"最/第一/100%/唯一"，"强效/优质/显著"等替代词。
7. **不擅自加 emoji**：默认正文不加 emoji，除非那哥明确要求。

## 7. Output Verification

每篇产出发布前必须自检：

| 检查项 | 通过标准 | 工具 |
|--------|---------|------|
| 字数 | 公众号 1500-3000 / 知乎 800-1500 | `wc -m` |
| v5.1 量化指标 | 句长/数字/反问/破折号/对话感 达标 | `scripts/qa_xingchen_v51.py` |
| Anti-patterns | 24 条全过 | `scripts/qa_anti_patterns.py` |
| 排版 | HTML 在浏览器可正常显示 | 浏览器截图 |
| Postiz 任务存在 | Postiz UI 出现 pending | 截图 |

## 8. Linked Skills

- `skill-forge` — 本 skill 是用 skill-forge 方法论孵化的第一个实战样本
- `guizang-social-card-skill` — 视觉素材生成时调用
- `xingchen-style-writing` (v5.1) — 文章风格核心
- `naming-writes` (agent) — 文章生产执行
- `painter` (agent) — 封面图生成
- `postiz` — 分发调度（自托管 Docker）

## How to Use

### 触发词
- "开始今日内容生产"
- "今天的选题日报呢"
- "把这个选题写成公众号文章"
- "这周写了多少篇"

### 启动流程
1. 确认 cron 已配置（每天 8:00 + 周日 20:00）
2. 那哥早上看到 Telegram 选题日报
3. 回复选题编号，触发自动生产
4. 文章到 Postiz 后，那哥审核并批准发布
5. 周日报收尾

## Folder Structure

```
xiaowei-content-automation/
├── SKILL.md                       # 本文件
├── references/                    # 7 份参考文档
├── scripts/                       # 6 个 Python 脚本
├── templates/                     # 日报 / Postiz JSON 模板
├── examples/                      # 选题日报 + 文章样例
└── assets/                        # 排版图标 / 样式资源
```