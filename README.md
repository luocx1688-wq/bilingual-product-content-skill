# Bilingual Product Content Skill

**From scattered product facts to a ready-to-review bilingual listing pack—with missing information and risky claims clearly flagged.**

An Agent Skill prototype for ecommerce sellers who need more than literal translation. It turns seller-provided product information into structured Chinese and English product content, buyer FAQs, customer replies, faceless video scripts, and a claim audit.

## Why use it?

A weak listing can hide useful product details. An overconfident listing can invent specifications or claims. This Skill is designed to help with both problems:

- **Save repeat work:** create a first draft of titles, selling points, descriptions, FAQs, replies, and video scripts from one product brief.
- **Write for buyers:** connect documented features to practical use cases and common purchase questions.
- **Localize naturally:** write Chinese and English for their readers, not as stiff line-by-line translations.
- **Spot information gaps:** flag missing dimensions, compatibility, package contents, conflicting supplier details, and claims needing evidence.
- **Keep claims aligned:** audit both languages for unsupported promises and mismatched specifications.

## What it can produce

- Chinese and English product titles and listing copy
- Product snapshots, positioning angles, and selling points
- Specification tables based only on supplied facts
- Buyer FAQs and customer support templates
- Faceless short-video hooks, shot lists, captions, and voiceovers
- Claim audits and a Content Readiness Score

The score measures content completeness and quality. It is not a prediction of sales or conversion.

## Trust boundaries

This is an Agent Skill instruction package, not a standalone app; it does not include an AI model, API credits, or automatic marketplace publishing. It requires an Agent Skills-compatible client. It does not independently verify products, suppliers, certificates, test reports, or marketplace policies. It does not guarantee traffic, rankings, conversion, sales, or legal compliance. Missing information is marked—not invented. Human review is required before publication.

## Install

This repository uses the Agent Skills folder convention.

The easiest route is the `skills` CLI:

```bash
npx skills add https://github.com/luocx1688-wq/bilingual-product-content-skill/tree/main/bilingual-product-content
```

Or manually copy the `bilingual-product-content/` folder into your agent's skills directory. Keep the folder name exactly `bilingual-product-content`; `SKILL.md` must be directly inside it. See [`bilingual-product-content/references/installation-guide.md`](bilingual-product-content/references/installation-guide.md) for details.

Installation paths differ by agent. Consult the documentation for the agent you use.

## Try these prompts

- “Build a Launch Pack from this product brief in Chinese and English.”
- “Give me five distinct title angles using only the supplied facts.”
- “Answer buyer objections about size and compatibility. Mark anything unknown.”
- “Create three faceless video concepts and list the claims I need to verify.”
- “Audit this listing for unsupported claims and Chinese-English inconsistencies.”
- “Rewrite this listing to be clearer without adding any product facts.”

## Repository contents

```text
.
├── bilingual-product-content/
│   ├── SKILL.md
│   ├── README.md
│   ├── LICENSE
│   ├── examples/
│   ├── references/
│   └── tests/
├── docs/
├── marketing/
├── README.md
├── README.zh-CN.md
├── LICENSE
└── CHANGELOG.md
```

## Status

Early prototype. The repository includes manual acceptance criteria and a hands-on validation plan; these tests have not yet been executed in a target agent environment. Marketing drafts are unpublished and must be checked against current platform rules before use.

## License

MIT. See [LICENSE](LICENSE).
