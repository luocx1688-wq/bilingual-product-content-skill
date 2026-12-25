# Installation Guide

This package follows the open Agent Skills folder format. One convenient installer is the community-maintained `skills` CLI from Vercel's open Agent Skills ecosystem.

## Requirements

- Node.js 22.20 or later for the current CLI release. Check your installed version with `node --version`.
- An AI agent client that supports Agent Skills.
- Internet access to fetch this public GitHub repository.

The installer supports many agent clients, but this specific Skill has not yet been runtime-tested in every client. Do not interpret installer support as proof that every client behaves identically.

## Install from GitHub

Run this command in a terminal:

```bash
npx skills add https://github.com/luocx1688-wq/bilingual-product-content-skill/tree/main/bilingual-product-content
```

The installer should discover the Skill in the selected folder and guide you through choosing a target agent and installation scope.

To target one agent explicitly, use a supported agent identifier, for example:

```bash
npx skills add https://github.com/luocx1688-wq/bilingual-product-content-skill/tree/main/bilingual-product-content --agent codex
```

Or:

```bash
npx skills add https://github.com/luocx1688-wq/bilingual-product-content-skill/tree/main/bilingual-product-content --agent claude-code
```

Agent identifiers and supported clients can change. Check the installer's current help and agent list before using a specific identifier.

## Verify installation

Use the CLI to list installed skills:

```bash
npx skills list
```

Then reload or restart the target agent if required and try:

```text
Use the Bilingual Product Content Skill in Launch Pack mode.
Here is my product information:
[Paste product facts and known limitations.]
Create a Chinese and English listing pack. Mark missing or conflicting facts. Do not invent specifications, certifications, or performance claims.
```

## Manual installation

If your agent supports manual Agent Skills folders:

1. Download or clone the repository.
2. Copy the entire `bilingual-product-content/` folder into the agent's skills directory.
3. Keep the folder name exactly `bilingual-product-content`.
4. Confirm that `SKILL.md` is directly inside the folder.
5. Reload the agent and follow its documentation for invoking custom skills.

Each agent may use a different directory and activation mechanism. Follow the target agent's official documentation.

## Troubleshooting

- **Skill not detected:** Check that the folder is named `bilingual-product-content` and contains `SKILL.md` at its root.
- **Installer cannot find the folder:** Confirm the direct GitHub URL and branch path.
- **Agent does not activate the Skill:** Reload the agent, verify custom skills are supported, and explicitly mention “Bilingual Product Content Skill” in the request.
- **Output is incomplete:** Provide the actual product facts, variant differences, package contents, and known limitations. Use `references/product-intake-template.md`.
- **Compatibility issue:** Record the client name and version, then report the exact behavior. Do not assume every Agent Skills client handles references and scripts identically.

## Important

This is an instruction-and-reference package, not a standalone app. It does not include an AI model, API credits, marketplace account, live keyword data, or automatic marketplace listing publication.
