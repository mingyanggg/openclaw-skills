# OpenClaw Skill Library

Reusable skills built with [skill-forge](./skill-forge/) methodology.

## Skills

| Skill | Version | Status | Description |
|-------|---------|--------|-------------|
| [skill-forge](./skill-forge/) | 0.1.0 | ✅ Active | Meta-skill: input any requirement → output a complete, landing-ready skill |
| [xiaowei-content-automation](./xiaowei-content-automation/) | 0.1.0 | ✅ Active | 1 人/小微企业内容自媒体自动化（公众号+知乎） |

## Architecture

```
skill-forge/  ← meta-skill（孵化其他 skill 的方法论）
xiaowei-content-automation/  ← 第一个用 skill-forge 孵化的实战 skill
```

## How to Use

### skill-forge

Read `skill-forge/SKILL.md` for the 5-phase methodology:
1. **INTAKE** — Collect requirements
2. **DESIGN** — Define boundaries, outputs, user stories
3. **BUILD** — Write SKILL.md + references + scripts
4. **VERIFY** — Run real tasks, validate outputs
5. **PACKAGE** — Bundle for delivery (Form A/B/C)

### xiaowei-content-automation

Read `xiaowei-content-automation/README.md` for quickstart.

## Conventions

- Each skill has: `SKILL.md` + `references/` + `scripts/` + `templates/` + `examples/`
- Each skill has: `README.md` + `LICENSE` (MIT) + `VERSION`
- All scripts are Python 3, macOS/Linux compatible
- All documentation in Chinese (简体中文)

## License

MIT
