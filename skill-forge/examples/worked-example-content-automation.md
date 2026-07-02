# Worked Example: 小微企业内容自媒体自动化 Skill

Full worked example of using skill-forge to build a real skill.

## Phase 1: INTAKE

```yaml
需求来源: custom        # 客户定制为主；订阅为远期目标
服务领域: content
借鉴资源:
  - external_skill: guizang-social-card-skill
  - internal_skill: 小绿书卡片系统
  - industry_case: 森林《AI二创文案系统7天赚2万+佣金》生财精华帖
客户规模:
  - team_size: "20-100"
  - has_dedicated_ops: yes
  - tech_savvy: medium
验收标准:
  - 量化产出: "一周3篇公众号文章 + 5条小红书图文 + 自动分发到3平台"
  - 可验证方式: "Obsidian 06-日记目录有新文件 + Postiz 发布队列有记录"
  - 验收角色: "客户运营负责人"
时间约束: "2周MVP可用，1月Standard"
预算约束: "客户预算 5-15万（首单），后续订阅 5000/月"
```

Exit sentence: "I am building a skill that produces one week of social-media content for a 20-100 person SME, and the operations lead will accept it when 3 WeChat articles + 5 Rednote posts are scheduled in Postiz with content files in their Obsidian folder."

## Phase 2: DESIGN

Boundary: 做 内容选题→生产→排版→分发（公众号+小红书+视频号）；不做 销售转化/客服/私域运营.

Output types:
1. 选题日报 (MD + JSON, daily cron, verify via Notion row)
2. 公众号文章 (MD + HTML, verify via Obsidian 06-日记)
3. 小红书图文 (PNG 套图, verify via 5 PNG files)
4. 视频号脚本 (MD + cover PNG, verify via MD + cover)
5. 分发队列 (JSON, verify via Postiz pending tasks)

User stories:
- 运营负责人：每天收到选题日报，挑 1-2 个执行
- 内容编辑：拿到选题→1 小时内完成公众号文章
- 老板：周末看一周数据复盘

Framework: 8 sections, Standard tier.

## Phase 3: BUILD
(SKILL.md skeleton first, then refs, scripts, templates.)

## Phase 4: VERIFY
(Real client case or simulated. Run all 5 layers.)

## Phase 5: PACKAGE
(Form A: package. Form B: SOW + playbook. Form C: deferred.)

## Failure Cases to Deposit
- Initial version had no DRAFT mode for client review
- First run produced 5 articles but no Postiz integration
- Pricing estimate missed DRAFT review cycle