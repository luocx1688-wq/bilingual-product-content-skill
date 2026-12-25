# Project Status

Last updated: 2026-12-25

## Current state

### Completed in repository
- [x] Public GitHub repository exists.
- [x] Installable Agent Skill is packaged in `bilingual-product-content/` with a CLI and manual installation guide.
- [x] Skill folder name matches the `name` field in `SKILL.md`.
- [x] Main instructions include launch, rewrite, title, FAQ, localization, video, and audit modes.
- [x] Fact statuses distinguish SUPPLIED, MISSING, CONFLICTING, and EVIDENCE_REQUIRED.
- [x] Seller intake template and category playbooks are included.
- [x] Copy frameworks and title scoring are included.
- [x] Claim-risk matrix and QA checklist are included.
- [x] Fictional bilingual examples and edge-case walkthroughs are included.
- [x] Ten manual acceptance scenarios are included.
- [x] GitHub Actions structural validation passed on commit `c59e7aaae3b4cb46176ba411679bb3502fa84242` (run `51756699633`), including Markdown formatting, fact-status checks, and package references.
- [x] Chinese landing page, faceless demo script, unpublished Xianyu / Xiaohongshu drafts, and a seven-day Xiaohongshu validation calendar are prepared.
- [x] Customer package inventory and digital-delivery requirements are specified.
- [x] Marketplace policy research and commercial edition roadmap are documented.
- [x] Public MIT license is included in both repository root and installable skill folder.

## Not yet completed

- [ ] Confirm the latest documentation-only commit's queued validation run completes successfully.
- [ ] Install and test in at least one target Agent Skills client.
- [ ] Execute all ten manual acceptance scenarios and save actual outputs.
- [ ] Verify compatibility and installation instructions for each client we claim to support.
- [ ] Produce a clean customer-facing delivery package. A separate file-generation service is currently unavailable; do not claim a custom ZIP has been produced.
- [ ] Build a differentiated paid Pro edition. The public MIT core is free and may be redistributed.
- [ ] Confirm the exact Xiaohongshu seller category, account eligibility, automatic delivery setup, and after-sales workflow for this AI Skill.
- [ ] Confirm Xianyu permits this exact digital AI Skill product and delivery method for the account.
- [ ] Collect genuine feedback and purchase-intent evidence before setting a paid price.

## Release gates

Do not call the product “ready to sell” until:
1. The Skill has been installed and exercised in a real supported client.
2. All ten test cases have recorded results, with zero critical failures.
3. The delivered package matches the exact advertised file list and compatibility claims.
4. The paid edition contains value not already available in the public MIT core.
5. The selected marketplace confirms the product category and digital delivery path.
6. The seller's own account is eligible and the seller has reviewed all listing and after-sales obligations.

## Account and platform handling

- The user retains control of all accounts, passwords, verification codes, identity checks, and payment settings.
- Xianyu's published legal statement restricts third-party agent or automated access without prior explicit written permission. Do not automate account access or listing actions.
- For Xiaohongshu and Xianyu, the account owner must complete any required identity, seller qualification, payment, and listing steps in the platform's permitted workflow.

## Current truthful description

This is a structured, free, MIT-licensed Agent Skill prototype with a differentiated fact-first bilingual content workflow. It is not yet a runtime-tested or paid, production-ready product.


## Additional operations assets (2026-12-25)
- [x] Added `docs/operations/DIGITAL-PRODUCT-DELIVERY-SPEC.zh-CN.md`: paid/free product separation, delivery state machine, support escalation, privacy minimization, and release gates.
- [x] Added `docs/operations/PLATFORM-RULES-CHECK-2026-12-25.zh-CN.md`: mainland Xiaohongshu and Xianyu public-rule findings plus account-level verification checklist.
- [x] Added `marketing/CONTENT-TEST-PLAN-14D.zh-CN.md`: a 14-day organic content validation plan with observable metrics and no fabricated algorithm claims.

## New platform findings to carry forward
- Xiaohongshu's official category notice states that the 2026-01-16 category adjustment closed the listed "自用闲置转让" categories and adjusted digital-product-related categories. The ordinary idle-transfer category must not be treated as the default route for a self-created repeat-sale digital product.
- Xiaohongshu has an official virtual-goods dispute rule, but that does not by itself establish that this specific Skill package is eligible for a particular personal-sale category or that the current account has access.
- Secondary sources report a Xiaohongshu "个人售卖" feature, but eligibility, digital-category scope, fees, and native delivery must be verified inside the user's own mainland account before listing.
- Xianyu's current published legal statement prohibits third-party automated access/operation without prior explicit written permission and necessary security/compliance assessment. No third-party automated account, listing, messaging, order, or after-sales operation is authorized by default.
- The public MIT core must not be repackaged as exclusive paid content. A paid edition is not ready until genuinely additional assets exist and are tested.

## Next account-dependent actions
1. User completes registration and any required identity checks in the mainland apps.
2. Inspect the actual account's feature access and seller eligibility without requesting passwords or verification codes.
3. Confirm exact permitted category and delivery method before publishing.
4. Complete and test the distinct paid extension package.
5. Only then prepare the final listing and enable platform-permitted customer support/delivery options.


## Pro Kit build progress (2026-12-25)
- [x] Added Pro Kit scope and separation from public MIT core.
- [x] Added product intake and fact-lock workflow.
- [x] Added bilingual listing production and localization audit workflow.
- [x] Added FAQ/customer-support knowledge-base workflow.
- [x] Added reusable listing-generation and bilingual-audit prompts.
- [x] Added fictional USB hub walkthrough with fact ledger and claim audit.
- [x] Added Pro Kit acceptance test matrix (15 scenarios).
- [ ] Run the acceptance suite against the actual skill/runtime; all cases remain NOT RUN until executed.
- [ ] Finish remaining templates, verify packaging and test install in target client.
- [ ] Confirm marketplace category eligibility and permitted delivery before sale.

The Pro Kit directory is an in-progress development asset set, not yet a finished paid deliverable. The public MIT core remains distinct and must not be represented as exclusive paid content.


## Pro Kit operational assets added (2026-12-25)
- [x] Added seller intake form with evidence sources, SKU isolation, and publication sign-off.
- [x] Added bulk SKU CSV import template.
- [x] Added FAQ knowledge-base CSV template with escalation flags and SKU scope.
- [x] Added bilingual consistency audit report template.
- [x] Added release-notes template with explicit test-evidence fields.
- [x] Added customer onboarding and first-run workflow.
- [x] Added order delivery and customer-support runbook with payment verification and manual escalation gates.
- [ ] Populate templates with real product data only after the product owner supplies verified facts.
- [ ] Run onboarding and delivery workflows end-to-end in the actual supported client and platform account; no live platform automation is enabled.


## Buyer-facing Pro Kit assets added
- [x] Added customer quickstart with two safe first-run task prompts and acceptance criteria.
- [x] Added product-page copy structure template with SKU/claim evidence checks.
- [x] Added manual acceptance run sheet for 15 scenarios; all statuses remain NOT RUN until actual execution.
- [x] Added mainland Xianyu listing detail draft, explicitly gated on category and delivery eligibility.
- [x] Added second batch of original Xiaohongshu educational post drafts; unpublished and requiring human review.
- [x] Added customer-support macro library covering pre-sale, payment, delivery, installation, quality, privacy, and escalation.
- [x] Added draft product release manifest; verification fields intentionally remain unverified.
- [x] Added release gate checklist and platform automation boundaries.
- [x] Expanded Pro Kit README with navigation and recommended buyer workflow.
- [ ] Resolve the packaging/release method and validate actual delivered files; manifest is not a ZIP/archive.
- [ ] Clarify the Pro Kit license terms before charging; do not imply the public MIT core is exclusive.
- [ ] Run actual target-client installation and manual QA; no test is marked PASS without evidence.


## Buyer policy and privacy assets added (2026-12-25)
- [x] Added Pro commercial-use notes distinguishing the public MIT base from separately scoped Pro materials; the notes are a draft, not legal advice.
- [x] Added buyer support and update policy with explicit exclusions, severity guidance, and unfilled service-contact placeholders.
- [x] Added product-data minimization and de-identification guide.
- [x] Added a buyer defect/feedback report template with privacy checks.
- [x] Updated the Pro Kit README navigation and draft release manifest to include these files.
- [ ] Review and finalize Pro license wording against the actual seller, sales platform, and applicable law before taking payment.
- [ ] Configure a real support channel and only advertise service hours/response targets that can be met.
- [ ] Reconcile the manifest with the final deliverable format and run all acceptance tests; verification remains NOT RUN / NOT VERIFIED.


## Category demonstration assets added (2026-12-25)
- [x] Added a fictional home-storage case covering dimensions, material gaps, capacity, load, waterproofing, and care claims.
- [x] Added a fictional apparel case separating size labels from garment measurements and blocking unsupported fit, comfort, and shrinkage claims.
- [x] Added a fictional electronics-adapter case separating connector shape from data rate, charging, OTG, video, and compatibility claims.
- [x] Updated the Pro Kit navigation and draft manifest to include all three examples.
- [ ] Run these examples through the target model/client and compare actual outputs against the claim audits; no runtime test is implied by adding the documents.


## Pro Kit automated repository validation added (2026-12-25)
- [x] Added `pro-kit/scripts/validate_pro_kit.py` to check manifest JSON and file references, required buyer assets, README relative links, fictional-example sections, and the 15-item QA/run-sheet identifiers.
- [x] Added `.github/workflows/validate-pro-kit.yml` to run the validator on Pro Kit changes.
- [x] Documented the local validation command and its limits in the Pro Kit README.
- [x] GitHub Actions Pro Kit structural validation passed on commit `e2c5775077af22896686138720be91f7d935c527` (run `51777455314`); the validator step and job completed successfully.
- [ ] This check is structural only; target-client runtime, manual QA, marketplace eligibility, and native delivery remain unverified.


## Public MIT license boundary review (2026-12-25)
- [x] Inspected the root LICENSE: it is a standard MIT grant with broad rights to use, copy, modify, distribute, sublicense, and sell covered software/documentation.
- [x] Added `pro-kit/legal/PUBLIC-REPOSITORY-LICENSE-BOUNDARY.zh-CN.md` to prevent misleading exclusivity claims about files already published in this public repository.
- [x] Updated the Pro commercial-use draft and README to warn that the public Pro Kit files may be covered by the root MIT license unless a valid, reviewed exclusion applies.
- [x] Updated the manifest with the license-boundary notice and the successful structural-check result.
- [ ] Obtain legal review of license scope before charging for any supposedly proprietary materials.
- [ ] Do not sell the currently public Pro Kit files as exclusive or claim that buyers cannot redistribute them under applicable MIT permissions.
- [ ] Build any future paid tier from independently authored, clearly licensed, separately delivered assets/services; no private paid repository has been created.


## QA protocol and English buyer assets (2026-12-25)
- [x] Expanded P01–P15 into reproducible acceptance tests with concrete prompts, required outcomes, prohibited outcomes, severity, and pass/fail rules.
- [x] Added English buyer quickstart with safe fact-lock and listing-generation prompts.
- [x] Added English support/update policy draft with privacy and escalation boundaries.
- [x] Updated the draft manifest and Pro Kit navigation to include the English assets.
- [ ] Execute all 15 cases in a real target client and record full redacted outputs; no runtime acceptance is implied.
- [ ] Translate and review the remaining buyer-facing materials before claiming full English-language parity.
- [ ] Complete the real support channel, service hours, and release version before any sale.


## Latest repository QA automation results (2026-12-25)
- [x] Pro Kit validator completed successfully on commit `19a3266f110f00562f2a5a47cb07b838d755fb89` (GitHub Actions run `51777895867`).
- [x] Base Agent Skill structural validator completed successfully on the same commit (run `51777895805`).
- [x] Manual run sheet now maps T01–T15 directly to the reproducible P01–P15 protocol and includes evidence, defect, and retest fields.
- [ ] Runtime/manual tests remain NOT RUN. CI only verifies repository structure, references, and package checks; it does not exercise model behavior.
- [ ] Target-client installation, platform category eligibility, and native digital delivery remain NOT VERIFIED.
