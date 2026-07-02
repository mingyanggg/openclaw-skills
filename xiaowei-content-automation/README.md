# 小微企业内容自媒体自动化 Skill

> 服务于 1 人公司 / 100 人以内小微企业，公众号 + 知乎双平台周内容自动化生产与分发。

## 快速开始

### 1. 安装

把这个 skill 复制到你的 agent workspace：

```bash
cp -r xiaowei-content-automation ~/.openclaw/workspace/skills/
```

### 2. 配置

- Obsidian vault 路径
- Telegram bot token（用于选题日报推送）
- Postiz 部署路径（默认 `~/AI项目/postiz/`）
- 内容工作目录（默认 `~/AI项目/content-automation/`）

### 3. 跑一次

```bash
# Step 1: 抓选题
python3 scripts/fetch_topics.py --date $(date +%Y-%m-%d) --output ~/AI项目/content-automation/daily/$(date +%Y-%m-%d)/candidates.json

# Step 2: 打分
python3 scripts/score_topics.py --input ~/AI项目/content-automation/daily/$(date +%Y-%m-%d)/candidates.json --top 8

# Step 3: 渲染日报
python3 scripts/render_daily_report.py --date $(date +%Y-%m-%d) --candidates ... --output /path/to/obsidian/99-收件箱/选题/...
```

### 4. 配置 cron

每天早上 8:00 触发：
- 抓选题 → 打分 → 渲染日报 → Telegram 推送

每周日 20:00 触发：
- 汇总本周产出 → 周报 → Telegram 推送

## 输出

5 类产出：
1. 选题日报（MD + Telegram）
2. 公众号草稿（MD + HTML）
3. 知乎草稿（MD）
4. 分发队列（JSON）
5. 周报（MD + Telegram）

## 自检

每篇文章发布前：

```bash
python3 scripts/qa_xingchen_v51.py --input draft.md
```

9 项硬指标 + 广告法合规检查。

## 三种交付形态

| 形态 | 适用 | 状态 |
|------|------|------|
| A. Skill 包 | 自己用 / 给客户 | ✅ 本 README |
| B. 定制服务 | 客户付人天 | 待做（DELIVERY-PLAYBOOK.md） |
| C. Agent 订阅 | 客户付费订阅 | 待做（agent/ 目录） |

## 质量保证

- v5.1 星辰风 9 项量化硬指标（脚本自检）
- Anti-Patterns 24 条（人工 review）
- 失败案例库（`references/failure-cases.md`）

## 版本

- v0.1（2026-07-02）— 第一个实战验证版本
- 通过 skill-forge 方法论孵化

## License

MIT