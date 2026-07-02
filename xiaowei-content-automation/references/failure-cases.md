# Failure Cases — 失败案例活账本

> 每一次踩坑都要写进来，不重复犯错

## 格式

```yaml
- date: YYYY-MM-DD
  phase: workflow-step
  failure: <what went wrong>
  root_cause: <why>
  fix: <what was changed>
  prevention: <new rule or anti-pattern added>
```

## 案例

### FC-001: 公众号排版脚本无 drawtext 替代（2026-07-02）
- **date**: 2026-07-02
- **phase**: Phase 4 Verify
- **failure**: 试图用 ffmpeg drawtext 加中文标题失败
- **root_cause**: macOS ffmpeg 8.1 编译时未包含 drawtext filter（无 libfreetype 依赖）
- **fix**: 改用 Python PIL + 系统字体（Hiragino Sans GB.ttc）生成 overlay PNG，再用 ffmpeg overlay 叠加
- **prevention**: 跨平台脚本先验证 ffmpeg filters 可用性，缺 drawtext 时降级到 PIL overlay

### FC-002: v5.1 数字阈值过严（2026-07-02）
- **date**: 2026-07-02
- **phase**: Phase 4 Verify（自检脚本调优）
- **failure**: 第一版 qa_xingchen_v51.py 数字上限设 50，财务密集型稿件（年入千万话题）频繁 false positive
- **root_cause**: 初始阈值参照通用稿件，没考虑财务/数据类内容天然数字密集
- **fix**: 数字阈值从 50 提到 80，并在自检输出中显示实际数字给那哥参考
- **prevention**: 任何量化指标的阈值都需要在 2-3 种类型稿件上跑一遍，财务/数据/故事三类稿件各跑一次定阈值

### FC-003: 广告法"最"误判（2026-07-02）
- **date**: 2026-07-02
- **phase**: Phase 4 Verify（自检脚本调优）
- **failure**: 第一版广告法检查把"第一条路径"/"最后"/"最快 1-3 个月"等中性用法都判违规
- **root_cause**: 简单 `in` 字符串匹配，没有上下文判断
- **fix**: 引入安全词豁免清单（第一条/第一次/第一步/最后/最终/最近/最多/最少/最佳实践/最快的/最大的等），只用严格违规词组（最强/最好/最优/最佳/最棒/最赞/最有效等）匹配
- **prevention**: 中文合规检查必须用"白名单豁免 + 黑名单精准匹配"双层逻辑，不能裸字符串匹配

### FC-004: Skill-forge 框架本身 — 自检脚本在 verify 阶段才暴露问题（2026-07-02）
- **date**: 2026-07-02
- **phase**: Meta-skill（skill-forge）
- **failure**: 设计 SKILL.md 时把"自检脚本要严格"写进了 Non-Negotiable，但阈值具体是多少要等真实稿件跑过才知道
- **root_cause**: 量化阈值是经验值，没有真实数据无法设定
- **fix**: 把"先在 3 种类型稿件上跑一遍定阈值"加入 failure-cases.md 作为新规则
- **prevention**: 任何 skill 自带的 QA 脚本，必须在 Build 阶段后用真实样本跑通，再写死阈值

### FC-005: zhihu-002 ID 跳号（2026-07-02）
- **date**: 2026-07-02
- **phase**: Phase 4 Verify（push_to_postiz.py）
- **failure**: 队列 JSON 里 zhihu 任务 ID 是 002 而不是 001
- **root_cause**: push_to_postiz.py 用一个共享 counter，wechat 任务占了 001 后 zhihu 自动 +1
- **fix**: (current) 暂不修复，跨平台分别用 wechat-/zhihu- 前缀已能区分
- **prevention**: 如果未来要做跨平台合并队列（如同一任务发多平台），必须改 ID 分配逻辑为 `<slug>-<platform>-<index>`

## 候选（待实战填入）

- 第一次跑 cron 时如果 fetch_topics.py 抓取超时怎么办？
- 那哥没回 Telegram 选题怎么兜底？
- Postiz 容器挂了文章卡在 queue 里怎么处理？
- v5.1 量化指标不达标时，是打回还是降级发布？
- 知乎答案被删（敏感词/外链）怎么恢复？