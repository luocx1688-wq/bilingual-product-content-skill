# Bilingual Product Content Skill

An Agent Skill prototype for creating accurate Chinese and English ecommerce content from seller-provided product information.

## What it does

- Extracts product facts into a structured fact ledger
- Flags missing, conflicting, and evidence-dependent claims
- Drafts Chinese and English product titles and descriptions
- Produces FAQs and customer support replies
- Writes faceless short-form video scripts
- Audits copy for unsupported or contradictory claims

## What it does not do

- Independently verify a product or supplier
- Certify legal, regulatory, or marketplace compliance
- Guarantee traffic, conversion, or sales
- Invent missing specifications or documentation

## Installation

This repository follows the Agent Skills folder convention.

1. Download or clone this repository.
2. Place the skill folder in the skills directory supported by your AI agent.
3. Ensure the folder contains `SKILL.md`.
4. Start a new task by asking the agent to use the Bilingual Product Content skill and provide the product information.

Exact installation paths vary by agent. Follow the documentation for the agent you use.

## Example requests

- “Create a Chinese and English listing from these product facts.”
- “Give me five accurate product title options.”
- “Write six FAQs without inventing specifications.”
- “Create a 30-second faceless product video script.”
- “Audit this listing for unsupported claims.”

## Repository structure

```text
.
├── SKILL.md
├── README.md
├── LICENSE
├── examples/
│   └── sample-product.md
└── tests/
    └── test-cases.md
```

## Status

Early prototype. The test cases are specification checks, not a claim of automated test execution or independent product validation.

## License

MIT. See [LICENSE](LICENSE).
