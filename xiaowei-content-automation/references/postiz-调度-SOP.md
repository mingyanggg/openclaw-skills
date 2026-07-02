# Postiz 调度 SOP

> 本地 Docker 自托管：`http://localhost:4007`
> 那哥审核 → 点 Approve → 自动定时发布

## Postiz 部署

- 部署路径：`~/AI项目/postiz/`
- 启动：`cd ~/AI项目/postiz && docker compose up -d`
- 依赖服务：postiz + postgres + redis + temporal（4 个 temporal 容器必须全跑）
- 配置：`docker-compose.yml` + `.env`

## Queue JSON 模板

```json
{
  "queue_date": "2026-07-02",
  "tasks": [
    {
      "id": "wechat-001",
      "platform": "wechat",
      "title": "AI 工具对 1 人公司最大的价值不是降本，是放大决策质量",
      "source_md": "/Users/michael/AI项目/content-automation/drafts/2026-07-02/wechat-xxx.md",
      "source_html": "/Users/michael/AI项目/content-automation/drafts/2026-07-02/wechat-xxx.html",
      "scheduled_at": "2026-07-02T20:00:00+08:00",
      "status": "pending",
      "cover_image": "/Users/michael/自媒体运营/openclaw项目输出库/图片素材/xxx.jpg"
    },
    {
      "id": "zhihu-001",
      "platform": "zhihu",
      "title": "AI 工具对 1 人公司最大的价值不是降本，是放大决策质量",
      "source_md": "/Users/michael/AI项目/content-automation/drafts/2026-07-02/zhihu-xxx.md",
      "scheduled_at": "2026-07-03T10:00:00+08:00",
      "status": "pending"
    }
  ]
}
```

## 调度时序

| 平台 | 默认时间 | 备注 |
|------|---------|------|
| 公众号 | 当日 20:00 | 晚间阅读高峰 |
| 知乎 | 次日 10:00 | 工作日上午 |
| 小红书（可选） | 当日 12:00 | 午休时段 |

## 生成流程

1. 调用 `scripts/push_to_postiz.py`
2. 生成 JSON 到 `~/AI项目/postiz/queue/<日期>.json`
3. 通过 Postiz API 导入（或手动 UI 导入）

## 那哥验收 Checklist

- [ ] 标题和封面图正确
- [ ] 公众号排版没有格式错乱
- [ ] 知乎答案没有公众号式 emoji 或导流
- [ ] 调度时间合理（不与已有任务冲突）
- [ ] 分类/标签正确

## 异常处理

| 异常 | 处理 |
|------|------|
| Postiz 容器挂了 | `docker compose restart postiz` |
| Temporal 任务卡住 | `docker compose restart temporal` |
| 队列文件错乱 | 备份后清空 `queue/` 重生成 |
| 那哥当天没确认 | 当日选题顺延到次日，不补发 |

## 数据回流

每周日 20:00 自动汇总：
- 本周发布数（公众号/知乎）
- 阅读/赞数（手动录入）
- Top 3 选题（按数据）
- Bottom 3 选题（按数据）
写入周报 → Telegram 推送

## 已知坑

- ❌ Postiz API Token 必须放在 `.env`，不进 git
- ❌ Temporal worker 断开会导致任务丢失，需监控
- ❌ 同一时间调度 >3 个任务会排队，建议错开 30 分钟
- ✅ 可以先创建任务再 Approve，那哥有时间预览