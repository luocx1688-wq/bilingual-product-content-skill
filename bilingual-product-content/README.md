# Bilingual Product Content Skill

This is the installable Agent Skill folder.

## Install

If you use the `skills` CLI, run:

```bash
npx skills add https://github.com/luocx1688-wq/bilingual-product-content-skill/tree/main/bilingual-product-content
```

Or copy this entire `bilingual-product-content` folder into the skills directory supported by your AI agent. Keep the folder name exactly `bilingual-product-content` and confirm that `SKILL.md` remains directly inside it. See [`references/installation-guide.md`](references/installation-guide.md) for requirements and troubleshooting.

The skill follows the open Agent Skills format. It is an instruction-and-reference package, not a standalone app. It does not include an AI model, API credits, marketplace account, live keyword data, or automatic listing publication. You need an AI agent client that supports Agent Skills. Compatibility and installation paths vary by agent, so test it in your target client before relying on it in production.

## Included

- `SKILL.md` — main instructions
- `references/` — installation guide, intake template, category playbooks, copy frameworks, claim-risk matrix, and QA checklist
- `examples/` — sample products, full launch example, copy-ready prompts, scored title lab, edge-case, rewrite, health-claim, and review walkthroughs, plus variant-safe batch example
- `tests/` — ten manual acceptance scenarios and their coverage map
- `scripts/validate_skill.py` — dependency-free package structure validator
- `LICENSE` — MIT license

This is the free public core. It does not guarantee sales, rankings, conversions, platform approval, or legal compliance.
