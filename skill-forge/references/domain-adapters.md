# Domain Adapters

A domain adapter is a list of hard constraints any skill in that domain must honor. Add adapters when new domain is encountered.

## Current Adapters

### content-automation
- Outputs must respect platform hard rules (尺寸/时长/格式)
- No fabricated statistics, screenshots, testimonials
- Anti-pattern audit must include platform-specific anti-patterns (e.g. PPT感)
- Verification must include human-eyes-on for visual outputs

### 2b-sales
- Outputs must respect Chinese 广告法 (no "最", "第一", "唯一", "100%")
- Pricing/contract outputs must be auditable by legal
- Customer-facing outputs must include compliance footer
- Verification must include "would a buyer sign this?" check

### enterprise-workflow
- Outputs must integrate with existing systems (CRM/ERP/钉钉/企微)
- Audit log generated for each execution
- Verification must include data-flow check

## How to Add New Adapter
1. Build ≥ 1 skill in new domain
2. Document hard constraints that emerged
3. Add adapter section here
4. Reference adapter from any new skill in that domain