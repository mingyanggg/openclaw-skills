# Anti-Patterns for skill-forge

Each: name, what it looks like, why it fails, how to detect, how to fix.

## AP-X-01: Building a skill no one asked for
Looks: agent invents skill from curiosity.
Fails: No buyer = no validation = wasted work.
Detect: Phase 1 has no quantified acceptance; user did not request.
Fix: Return to Phase 1, demand real buyer/need.

## AP-X-02: Copying without understanding
Looks: clones structure without grasping the failure modes it was designed for.
Fails: New failures have no answer.
Detect: agent cannot explain "why does this section exist?" for copied elements.
Fix: For each copied section, write "this exists because failure X happened."

## AP-X-03: Framework rigidity
Looks: refuses to modify framework when domain demands.
Fails: Overconstrained skills miss actual need.
Detect: cites framework rules to deflect reasonable modifications.
Fix: Modify framework, document in failure-cases.md, proceed.

## AP-X-04: Not depositing lessons
Looks: fixes problems locally, nothing enters failure-cases.md.
Fails: Next agent repeats.
Detect: failure-cases.md not growing after builds.
Fix: Each fix must be added as new entry before delivery.

## AP-X-05: Confusing skill with packaging
Looks: Phase 3-5 packaging before core works.
Fails: No packaging saves a broken core.
Detect: Form A/B/C work before Phase 4 passes.
Fix: Packaging is Phase 5. Core first.

## AP-INT-01: No quantified acceptance
Looks: Phase 1 ends with "user wants a skill for X" but no measurable success criterion.
Fix: Force "I will accept this when [specific artifact with specific format]."

## AP-DES-01: Output without verification
Looks: Output type listed without verification method.
Fix: Every output type includes format + verification.

## AP-BLD-01: SKILL.md as marketing
Looks: SKILL.md reads like brochure, not operational.
Fails: Brochure impresses buyers but does not guide work.
Fix: Each section answers "what does agent DO here?" not "why is this skill great?"

## AP-BLD-04: Skipping anti-patterns
Looks: skill ships without references/anti-patterns.md or with stub.
Fix: Anti-patterns mandatory even at MVP.

## AP-BLD-05: Generated artifacts in skill root
Looks: loose PNG/MOV/MD next to SKILL.md.
Fails: Pollutes source, breaks version control.
Fix: Use local-tests/<slug>/ pattern.

## AP-VER-01: Declaring success without run
Looks: Phase 4 ends with "looks correct."
Fix: Real artifact from real input, with timestamps and file paths.

## AP-VER-02: Skipping anti-pattern audit
Looks: Phase 4 skipped anti-pattern check.
Fix: Anti-pattern audit mandatory before Phase 5.

## AP-PKG-01: No README
Looks: no installation/quickstart.
Fix: README mandatory for any delivery form.

## AP-PKG-02: No LICENSE
Looks: no license file.
Fix: AGPL-3.0 or MIT minimum. Without license, buyers cannot legally use it.

## AP-VER-05: Hardcoding QA thresholds without real samples
Looks: QA script has hardcoded thresholds (e.g. "max 50 numbers") that were never tested against real content types.
Fails: Either false positives (legitimate content fails) or false negatives (bad content passes).
Fix: Every QA threshold must be calibrated by running 2-3 different content types through the script first. Adjust thresholds based on observed distributions.
Evidence: First version of xiaowei-content-automation's qa_xingchen_v51.py had number threshold at 50; legitimate financial content (e.g. "年入千万" with 60+ numbers) failed. Adjusted to 80 after running.

## AP-VER-06: Naive keyword matching for compliance
Looks: Checking for forbidden words with simple `if "X" in text`.
Fails: Mass false positives on legitimate phrases ("第一条路径", "最后", "最快 1-3 个月" all flagged).
Fix: Use whitelist exemption + black list precise match. For Chinese compliance, always include context-aware check.
Evidence: First version of advertising_law check in qa_xingchen_v51.py was unusable because every business article contained "第一条/第一步/最后" patterns.