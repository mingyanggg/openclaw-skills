# SKILL.md Skeleton Checklist

Binary pass/fail structural audit. Any FAIL = skill does not meet its declared tier.

## YAML Frontmatter (mandatory all tiers)

- [ ] `name:` exists, kebab-case, matches folder name
- [ ] `description:` exists, ≤ 160 bytes, starts with a verb describing what the skill produces

## Section 1: Name + Description
PASS: see above.
FAIL: name in Chinese (breaks loading); description > 160 bytes; "helps you do X" instead of "generates X".

## Section 2: What To Produce (scope)
PASS:
- ≥ 3 specific output types
- Each has trigger condition
- Output format named (PNG / MD / MOV / etc.)
FAIL: "this skill helps with content creation" (vague).

## Section 3: What NOT To Produce (anti-scope)
PASS:
- ≥ 3 anti-scope items
- Each is a concrete request pattern
- States redirect (e.g. "use skill Y")
FAIL: empty; only "we don't do X" without redirect.

## Section 4: Core Principle (philosophy)
PASS:
- 3-7 guiding principles
- Each operational, testable
FAIL: "we believe in quality" (not testable); > 7 (dilutes priority).

## Section 5: Required References (links)
PASS:
- Lists every file in references/ that SKILL.md references
- Each reference has trigger condition ("read this when X")
- No dangling references
FAIL: "See references" with no specific filenames.

## Section 6: Workflow Steps
PASS:
- ≥ 4 numbered steps
- Each has explicit Entry Condition
- Each has explicit Exit Condition
- Atomic (can execute without reading other steps)
FAIL: vague steps; no exit conditions.

## Section 7: Non-Negotiables (rules)
PASS:
- ≥ 5 hard rules
- Each checkable against an output
- Violation consequences stated
FAIL: aspirational rules; no consequences.

## Section 8: Linked Skills
PASS:
- Lists skills that this one calls or that call this one
- States interaction pattern for each
FAIL: empty when clearly dependent.

## Folder Structure Audit

**MVP**:
- SKILL.md exists
- references/ has ≥ 1 file
- assets/ or scripts/ exists (or N/A declared)

**Standard**:
- All MVP
- references/ has ≥ 5 files
- ≥ 1 seed template works
- ≥ 1 executable script

**Premium**:
- All Standard
- references/ has ≥ 8 files
- scripts/ has ≥ 3 files
- examples/ has ≥ 1 worked example
- Three delivery forms (A/B/C) each have a documented template