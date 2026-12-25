# Digital Product Packaging Specification

Status: specification only. No customer-ready ZIP or paid Pro package has been generated.

## Intended free-core download

Folder: `bilingual-product-content/`

Version: 0.2.0

Format: UTF-8 Markdown files plus one dependency-free Python validation script.

Included files:
- `SKILL.md`
- `README.md`
- `LICENSE`
- `examples/sample-product.md`
- `examples/launch-pack-example.md`
- `examples/title-lab-example.md`
- `examples/prompt-library.md`
- `examples/edge-case-walkthroughs.md`
- `examples/variant-safe-batch-example.md`
- `examples/rewrite-health-and-review-walkthroughs.md`
- `examples/rewrite-health-and-review-walkthroughs.md`
- `references/installation-guide.md`
- `references/product-intake-template.md`
- `references/quality-checklist.md`
- `references/category-playbooks.md`
- `references/copy-frameworks.md`
- `references/claim-risk-matrix.md`
- `tests/test-cases.md`
- `tests/test-coverage-map.md`
- `scripts/validate_skill.py`
- `scripts/validate_skill.py`

## Customer-facing compatibility statement

Until real installation testing is completed, use this wording:

“Agent Skills format package. Installation paths and compatibility vary by AI agent. Check your agent's support for the open Agent Skills format and test the included instructions before using it in production.”

Do not claim compatibility with named clients until each has been tested.

## Required package metadata for any future paid edition

- Product name and version
- Exact file inventory and formats
- Supported Agent Skills clients and versions
- Installation instructions for each supported client
- License and permitted usage (personal / commercial / redistribution / modification)
- Update period and what updates include
- Support channel and response window
- Known limitations
- Refund / after-sales terms consistent with the marketplace
- SHA-256 checksum or other integrity check for the delivered archive

## Packaging and delivery gates

- [ ] Confirm all files in the inventory are present.
- [ ] Run the structural validator successfully.
- [ ] Install the package in at least one named target client.
- [ ] Execute all ten manual acceptance tests and save actual outputs.
- [ ] Create and inspect the final archive.
- [ ] Confirm the archive opens and preserves the directory name `bilingual-product-content`.
- [ ] Ensure the delivery file matches the marketplace listing exactly.
- [ ] Confirm the selected platform's required automatic delivery and after-sales workflow.

## Current limitation

The data-analysis file-generation capability is temporarily unavailable, so a custom ZIP archive has not been created. Do not claim that the folder in GitHub is already a packaged downloadable archive. The GitHub repository remains the current source of truth.
