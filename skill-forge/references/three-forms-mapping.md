# Mapping One Core Skill to Three Delivery Forms

The same skill core can be packaged three ways. Core (SKILL.md + refs + scripts + templates) does not change. What wraps it changes.

## Form A: Skill Package

Buyer: technical user, SaaS reseller, online shop.

Wrapper:
```
README.md    ← installation + 3-min quickstart
LICENSE      ← MIT or AGPL-3.0
VERSION      ← semver
```

Distribution: Git repo or ZIP.
What buyer does: clones, installs, runs.

## Form B: Custom Service

Buyer: SME buying定制.

Wrapper (adds to Form A):
```
DELIVERY-PLAYBOOK.md   ← service playbook, 人天 estimates
CUSTOMER-CHECKLIST.md  ← acceptance checklist
PRICING.md             ← tiered pricing
SOW-TEMPLATE.md        ← statement of work template
```

Distribution: Proposal + SOW + handover.
What buyer does: signs SOW, pays, receives skill + service.

## Form C: Agent Subscription

Buyer: non-technical user, retention customer.

Wrapper (adds to Form A):
```
agent/
├── bot.py          ← Telegram/Discord/WeChat entry
├── config.yaml
├── runtime.py      ← loads skill into agent context
└── handlers/
ADMIN-PANEL.md      ← hosting instructions
BILLING.md          ← subscription tiers
```

Distribution: hosted bot URL + admin credentials.
What buyer does: adds bot as friend, uses via chat.

## When NOT to Support All Three Forms

A skill only supports forms that have been packaged. Do not list Form C if agent/ not built.

- MVP tier: only Form A
- Standard: Form A + B
- Premium: Form A + B + C