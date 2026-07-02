---
name: "skill-forge"
description: "Meta-skill: input any requirement → output a complete, landing-ready, verifiable skill. Generate+Audit+Iterate. Three delivery forms."
---

# Skill Forge — Meta Skill for Making Skills

> **This skill does NOT produce content. It produces OTHER skills.**

## What This Skill Is For

Use this skill when:

- You need to **create a new skill** from scratch, from a description, or from a requirement document.
- You need to **audit an existing skill** for completeness, quality, and landing readiness.
- You need to **iterate** on a skill based on failed use cases or new requirements.
- You are entering a new domain (2B sales, content automation, compliance, etc.) and need a reusable method.
- You are building a service/product line that **sells skills or skill-based services** to customers.

Do NOT use this skill for:

- Producing content directly (use a content skill, e.g. guizang-social-card-skill).
- Producing one-off artifacts that do not need to be reproducible.

## Core Philosophy (Non-Negotiable)

1. **需求导向** — A skill exists to solve a real demand. Patterns are scaffolding, not cages.
2. **框架完备→skill 精准** — A complete framework is the prerequisite for accurate behavior.
3. **失败定义清晰** — A skill that cannot land, produces nothing, or produces low quality is a failed skill. Target-driven.
4. **三种交付形态并行** — Same core must support Form A (package), B (custom service), C (agent subscription). Modularity mandatory.
5. **领域无关** — No domain assumptions in the framework. Add a domain adapter per skill.
6. **实战反哺** — Every skill built must deposit failure cases and successful patterns back into the framework.

## The Three Delivery Forms

| Form | Description | Typical Buyer | Output |
|------|-------------|---------------|--------|
| **A. Skill Package** | SKILL.md + templates + scripts + refs | Technical buyer, SaaS resellers | ZIP / Git repo |
| **B. Custom Service** | Skill + delivery playbook + 人天报价 | SMEs buying定制 | Proposal + SOW |
| **C. Agent Subscription** | Skill + Telegram/Discord bot + hosted runtime | Non-technical buyers, retention | Live bot + admin panel |

Same core skill exposes all three interfaces. Build core first, then wrap.

---

## The Five-Phase Method

```
Phase 1: INTAKE          (What is being built?)
Phase 2: DESIGN          (What must it look like?)
Phase 3: BUILD           (How do we construct it?)
Phase 4: VERIFY          (Does it actually work?)
Phase 5: PACKAGE & ITERATE (Ready for delivery?)
```

Each phase has explicit entry conditions, exit conditions, anti-pattern guards. Cannot advance phases until exit conditions are met.

---

## Phase 1: INTAKE

### Entry Conditions
- User has described a need (even vaguely).
- No build work has begun.

### Required Inputs (collect all, no skipping)

```yaml
需求来源: internal | custom | subscription   # 决定交付形态优先级
服务领域: content | 2b | enterprise_workflow | domain_agnostic
借鉴资源:
  - external_skill: <url or path>
  - internal_skill: <name>
  - industry_case: <description>
客户规模:
  - team_size: "1" | "3-20" | "20-100" | "100+"
  - has_dedicated_ops: yes | no
  - tech_savvy: low | medium | high
验收标准:
  - 量化产出: "<e.g. 一周3篇小红书 + 1篇公众号>"
  - 可验证方式: "<e.g. 文件已写入指定目录 + Notion 笔记链接>"
  - 验收角色: "<who signs off>"
时间约束: "<e.g. 1周可用 / 1月完善>"
预算约束: "<if any, for paid skills>"
```

### Exit Conditions
- All 8 fields above are filled OR user has explicitly waived non-critical ones.
- Agent can state in one sentence: "I am building a skill that does X for Y buyers, and they will accept it when Z is true."

### Anti-Patterns (Phase 1)
- AP-INT-01: Starting to build without a quantified acceptance criterion.
- AP-INT-02: Assuming the user wants a skill package when they actually need a service.
- AP-INT-03: Inheriting unverified assumptions from prior conversations.

---

## Phase 2: DESIGN

### Entry Conditions
- Phase 1 exit conditions met.
- No actual code/file/HTML written yet.

### Required Outputs

#### 2.1 Boundary Statement (做/不做)
Borrow from guizang-social-card-skill's "What To Produce / Do Not Use For" pattern.

#### 2.2 Output Type List
Each output type must specify:
- Trigger condition
- Format (PNG / MD / video / structured data / etc.)
- Quality threshold
- Verification method

#### 2.3 User Stories
- Minimum 3 user stories covering different buyer personas.
- Each story: role → trigger → action → outcome.

#### 2.4 Success Criteria (Quantified)
- Must mirror the acceptance criteria from Intake.
- Include: latency, accuracy, coverage, reusability.

#### 2.5 Framework Compliance Plan
Declare which of these 8 sections will exist in SKILL.md:
1. Name + description (YAML frontmatter)
2. What To Produce (scope)
3. What NOT To Produce (anti-scope)
4. Core Principle (philosophy)
5. Required References (links to references/)
6. Workflow Steps (numbered, each with entry/exit)
7. Non-Negotiables (rules that cannot be broken)
8. Linked Skills (interaction with other skills)

### Exit Conditions
- Boundary statement written and approved by user.
- At least 3 output types defined.
- At least 3 user stories written.
- Framework compliance plan committed.

### Anti-Patterns (Phase 2)
- AP-DES-01: Output types without verification methods.
- AP-DES-02: Skipping the "what NOT to produce" section.
- AP-DES-03: User stories all describing the same persona.

---

## Phase 3: BUILD

### Entry Conditions
- Phase 2 exit conditions met.
- Agent has explicit permission to write files.

### Required Artifacts

#### 3.1 SKILL.md (the spine)
Must contain all 8 sections from Phase 2.5. Each section has minimum content requirements; see `references/skeleton-checklist.md`.

#### 3.2 Reference Document System (5-7 categories)
Recommended categories (pick 5-7):
1. **Specs** — platform/format hard rules
2. **Style** — visual/tonal rules
3. **Recipes** — template patterns
4. **Components** — reusable building blocks
5. **QA** — quality checks
6. **Workflow** — process SOPs
7. **Anti-Patterns** — failure patterns to avoid

Each category must contain at least one reference file with concrete examples.

#### 3.3 Seed Templates / Scaffolds
- At least 1 starter file new users can copy and modify.
- Seed must wire up all dependencies (fonts, colors, scripts).

#### 3.4 Tool Scripts
- Scripts executable on macOS/Linux minimum.
- Each script must have a header comment with usage and output format.

#### 3.5 Domain Adapter Layer (if applicable)
- For non-content skills: list domain-specific hard constraints.

### Build Order (mandatory)
1. SKILL.md skeleton first (8 sections, even if empty placeholders)
2. Seed template (so dependencies are wired)
3. Reference docs (start with Specs and Anti-Patterns)
4. Scripts (only after templates exist)
5. Examples / test cases (so verification has something to bite on)

### Exit Conditions
- SKILL.md exists with all 8 sections, no empty placeholders.
- At least 5 reference docs exist with concrete content.
- At least 1 seed template works when copied.
- At least 1 script runs without error.
- File structure matches `references/skeleton-checklist.md`.

### Anti-Patterns (Phase 3)
- AP-BLD-01: Writing SKILL.md as marketing copy instead of an operational document.
- AP-BLD-02: Reference docs that are abstract advice without concrete examples.
- AP-BLD-03: Scripts that depend on undocumented system tools.
- AP-BLD-04: Skipping the anti-patterns reference.
- AP-BLD-05: Putting generated artifacts in the skill root (use `local-tests/<slug>/` pattern).

---

## Phase 4: VERIFY

### Entry Conditions
- Phase 3 exit conditions met.
- A real test case exists (provided by user, or auto-generated).

### Verification Layers

#### 4.1 Structural Audit (机械化)
Run `references/skeleton-checklist.md` as a checklist. Missing sections, empty placeholders, missing files → FAIL.

#### 4.2 Live Run (实战)
- Pick a representative task from user stories.
- Execute end-to-end without manual intervention.
- Capture: input, intermediate artifacts, final output, time taken, errors encountered.

#### 4.3 Output Quality Check
- Each output type from Phase 2.2 must be produced at least once.
- Each output must pass its declared verification method.
- Outputs must be human-readable, not raw logs.

#### 4.4 Anti-Pattern Audit
- Run `references/anti-patterns.md` against the produced skill.
- Any hit = FAIL, must fix and re-verify.

#### 4.5 Cross-Domain Compatibility (if claimed)
- Test skill on a request outside original domain.
- If cannot handle, document the scope limit.

### Exit Conditions
- All 5 verification layers pass.
- At least 3 real tasks run end-to-end.
- Failure modes documented in `references/failure-cases.md`.

### Anti-Patterns (Phase 4)
- AP-VER-01: Declaring success without a real run.
- AP-VER-02: Skipping anti-pattern audit because "it looks fine."
- AP-VER-03: Marking verification complete on first try without iteration.
- AP-VER-04: Hiding failures instead of documenting them.

---

## Phase 5: PACKAGE & ITERATE

### Entry Conditions
- Phase 4 exit conditions met.

### Package for Three Delivery Forms

#### Form A: Skill Package
```
output/<skill-name>-package/
├── SKILL.md
├── references/
├── assets/  (or templates/)
├── scripts/
├── examples/
├── README.md
├── LICENSE
└── VERSION
```
Bundle as ZIP or push to Git repo.

#### Form B: Custom Service (adds to Form A)
```
├── DELIVERY-PLAYBOOK.md
├── CUSTOMER-CHECKLIST.md
├── PRICING.md
└── SOW-TEMPLATE.md
```

#### Form C: Agent Subscription (adds to Form A)
```
├── agent/
│   ├── bot.py
│   ├── config.yaml
│   └── runtime.py
├── ADMIN-PANEL.md
└── BILLING.md
```

### Iteration Loop
```
User uses skill → reports failure or new requirement
  → Phase 1 (re-intake the new requirement)
    → Phase 4 (verify the fix)
      → Phase 5 (re-package)
        → Document new failure case in references/failure-cases.md
```

### Exit Conditions
- All three delivery forms have their declared artifacts.
- A changelog entry exists for this version.
- Failure cases from this build are recorded.

### Anti-Patterns (Phase 5)
- AP-PKG-01: Shipping a skill without a README.
- AP-PKG-02: No LICENSE — buyers cannot legally use it.
- AP-PKG-03: Treating Form A/B/C as separate skills instead of one skill with three packaging options.

---

## Completeness Tier System

| Tier | SKILL.md Sections | Reference Docs | Scripts | Time to Build | Use When |
|------|-------------------|----------------|---------|---------------|----------|
| **MVP** | 8 sections, can be thin | 2-3 (must include Anti-Patterns) | 0-1 | 1-3 days | Internal prototype |
| **Standard** | 8 sections, all filled | 5-7 | 2-3 | 1-2 weeks | Customer delivery, paid product |
| **Premium** | 8 sections + linked skills + 3 delivery forms | 8-10 | 5+ | 2-4 weeks | Subscription product, scalable service |

Build to the tier that matches delivery target. Promoting to a higher tier requires re-running Phase 4 verification.

---

## Anti-Patterns (Cross-Phase)

- **AP-X-01: Building a skill no one asked for.** Demand-driven, not curiosity-driven.
- **AP-X-02: Copying without understanding.** Must grasp failure modes the structure was designed to handle.
- **AP-X-03: Framework rigidity.** Modify framework when domain demands it, but document why.
- **AP-X-04: Not depositing lessons.** Every skill must add at least one entry to references/failure-cases.md or anti-patterns.
- **AP-X-05: Confusing skill with packaging.** Skill (SKILL.md + refs + scripts) is the value. Packaging is reversible.

---

## Non-Negotiables

1. **No skill ships without a real run.** Phase 4 mandatory, even for MVP.
2. **No skill ships without Anti-Patterns.** Even MVP tier requires a minimal anti-patterns reference.
3. **No skill ships without verification method for each output type.** "Looks good" is not a method.
4. **No skill claims a delivery form it has not tested.** If Form C not packaged, do not list as supported.
5. **No skill repeats a documented failure.** Check `references/failure-cases.md` before each phase.

---

## How to Use This Skill

### Trigger Phrases
- "帮我做一个 skill，需求是 ……"
- "用 skill-forge 审查这个 skill"
- "我要孵化一个 [领域] 的 skill，按标准流程走"
- "基于 [外部 skill]，做一个我们自己的版本"

### Required Workflow

1. Confirm user has provided enough info for Phase 1. If not, run Intake.
2. Walk through Phase 1 → 5 in order. Do not skip phases.
3. At each phase boundary, present exit conditions for user confirmation.
4. If a phase fails, return to relevant earlier phase — do not silently advance.
5. After Phase 5, ask user: "哪个交付形态先做？" (Form A/B/C priority).

### Linked Skills

- `guizang-social-card-skill` — example of Premium-tier content skill; use as reference for structure.
- `skill_workshop` — the OpenClaw tool for proposing/applying skills. Use for any durable skill changes.

---

## Reference Documents

- `references/skeleton-checklist.md` — structural audit checklist.
- `references/anti-patterns.md` — full list of cross-phase anti-patterns with examples.
- `references/failure-cases.md` — log of failed builds and root causes.
- `references/tier-promotion-criteria.md` — what it takes to move MVP → Standard → Premium.
- `references/domain-adapters.md` — how to add domain-specific hard constraints.
- `references/three-forms-mapping.md` — how to map one core skill to Forms A/B/C.
- `examples/worked-example-content-automation.md` — full worked example.
