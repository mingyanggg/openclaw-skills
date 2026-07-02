# Tier Promotion Criteria

A skill moves MVP → Standard → Premium only when it satisfies next tier requirements AND has been re-verified.

## MVP → Standard

### Requirements
- All MVP skeleton checks pass (see skeleton-checklist.md)
- ≥ 5 reference docs with concrete content
- ≥ 1 seed template copied and modified by real user (or sub-agent)
- ≥ 1 executable script runs successfully end-to-end
- ≥ 3 user stories executed end-to-end
- All outputs have verification method, each verified once

### Re-verification
- Re-run Phase 4 against Standard tier checklist
- New FAIL = fix before promotion

### Typical trigger
- Skill delivered to customer who is not original developer

## Standard → Premium

### Requirements
- All Standard
- ≥ 8 reference docs
- ≥ 3 executable scripts
- examples/ with ≥ 1 worked example from start to finish
- All three delivery forms (A/B/C) have documented output template
- Linked skills section identifies all dependencies and integrations
- Failure cases log has ≥ 5 entries, each with prevention rules

### Re-verification
- Cross-domain test (use skill outside original domain)
- Document result and scope limits in SKILL.md

### Typical trigger
- Skill sold as subscription product
- Multiple buyers using without developer involvement