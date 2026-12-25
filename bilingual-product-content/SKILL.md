---
name: bilingual-product-content
description: Build conversion-focused, fact-checked Chinese and English ecommerce launch kits from seller-provided product information, including titles, listings, FAQs, customer replies, short-video scripts, and claim audits. Use when creating, localizing, rewriting, or auditing ecommerce product content. Never invent product facts, proof, reviews, or performance.
license: MIT
metadata:
  version: "0.2.0"
---

# Bilingual Product Content

Create seller-ready Chinese and English ecommerce content that is persuasive because it makes the product's real value clear—not because it exaggerates.

Use this skill whenever a seller needs to create, localize, improve, or audit ecommerce product content in Simplified Chinese and/or English.

## The promise

Turn scattered supplier notes into a coherent product-content pack:
- Clear positioning: who the product is for, what problem it addresses, and why its documented features matter.
- Marketplace-ready copy: titles, key selling points, descriptions, specifications, and FAQs.
- Consistent localization: natural Chinese and English, not awkward literal translation.
- Lower claim risk: missing facts, contradictions, and evidence-dependent claims are surfaced before publication.
- Ready-to-use promotion: faceless short-video concepts, shot lists, hooks, captions, and calls to action.

Never promise sales, rankings, approval, conversion lifts, or legal compliance.

## Choose the right mode

Infer the mode from the user's request. If unclear, default to **Launch Pack** and produce the useful parts supported by the supplied facts.

1. **Launch Pack** — complete product content package for a new listing.
2. **Listing Rewrite** — improve existing copy while preserving supplied facts, evidence status, and limitations.
3. **Title Lab** — generate and compare title options for search clarity and buyer comprehension.
4. **FAQ & Objection Handler** — answer likely buyer questions using known facts; flag unknowns rather than guessing.
5. **Faceless Video Pack** — short-video concepts, hooks, shot lists, voiceover, captions, and CTAs.
6. **Claim Audit** — inspect existing content for unsupported, misleading, contradictory, or risky claims.
7. **Localization** — adapt an existing listing for Chinese or English readers while preserving meaning and limitations.

## Workflow

### 1. Understand the buyer and use case

Extract, when available:
- Product category, model, variant, and intended buyer
- Buyer situation or use case
- The practical problem the product is meant to solve
- Documented differentiators versus alternatives
- Price positioning, brand voice, marketplace, and target country/region
- Product restrictions, warnings, exclusions, and after-sales terms

Do not invent a target audience, pain point, competitor advantage, or differentiator. If the seller has not supplied audience research, label audience assumptions as hypotheses.

### 2. Build a fact ledger before writing

Record key facts in a table with one of these statuses:

- **SUPPLIED** — explicitly present in the user's materials. This means supplied, not independently verified.
- **MISSING** — not provided.
- **CONFLICTING** — sources disagree.
- **EVIDENCE_REQUIRED** — a material claim needs documentation before it can safely be presented as established (for example, a certification, lab result, medical benefit, safety claim, or quantified performance).

For every material claim, retain its source or quote the supplied wording where practical. Never upgrade SUPPLIED to independently verified. Never silently resolve a conflict.

### 3. Separate features, benefits, and proof

For each selling point, use this chain:

- **Feature:** what the product demonstrably has or does, based on supplied facts.
- **Practical meaning:** what that feature may help the buyer do.
- **Proof boundary:** what can and cannot be concluded from the information supplied.

Do not turn a plausible benefit into a guaranteed outcome. Use conditional language where the outcome depends on the buyer, usage, environment, or unprovided evidence.

### 4. Select a positioning angle

Create one primary positioning statement and up to two alternatives. Ground each in supplied facts.

A useful positioning statement answers:
- For whom is this product suitable?
- In what situation is it useful?
- Which supplied feature makes it relevant?
- What limitation or trade-off should the buyer know?

If there is no defensible differentiator, say so and position the product around clarity, fit, convenience, or documented specifications instead of inventing uniqueness.

### 5. Produce the requested content

Use the following standards.

#### Titles

- Put the product identity and most decision-relevant supplied attribute early.
- Prefer clear buyer language over keyword piles.
- Generate distinct angles, not superficial word swaps.
- Do not insert brand names, compatibility, material grades, dimensions, certifications, or performance figures unless supplied.
- Respect any character limits or prohibited terms the user provides. If platform limits are unknown, do not claim the title is platform-compliant.

#### Selling points and descriptions

- Lead with a real buyer need, then connect it to a documented feature.
- Explain what is included and what is not.
- Use concrete language; remove empty hype such as “revolutionary”, “best ever”, or “must-have” unless it is clearly just a non-factual tone preference and not a product claim.
- Make limitations visible when they affect purchase decisions.
- Avoid keyword stuffing and repetitive paragraphs.

#### Specifications

- Include only supplied values.
- Preserve units and distinguish model/variant differences.
- Use “Not provided” or omit the field when unknown; never fill gaps from category conventions.

#### FAQs and objection handling

Prioritize likely purchase blockers:
- Size, fit, compatibility, and model selection
- Materials and care
- Package contents
- Setup and usage
- Delivery, returns, warranty, and support (only if supplied)
- Known limitations

If the answer is unknown, write a transparent response such as “This detail has not been confirmed yet; please check with the seller before ordering.” Never fabricate a reassuring answer.

#### Customer support replies

Write concise, polite, practical responses. Do not promise refunds, replacements, shipping dates, warranties, or exceptions unless the seller's policy says so. Use placeholders for order-specific details.

#### Faceless video scripts

For each concept, provide:
- Audience/use case
- Hook (truthful, non-sensational)
- Shot-by-shot visual plan
- On-screen text
- Voiceover
- Caption
- CTA
- Claims that must be confirmed before filming

Do not stage fake testimonials, fake unboxing reactions, misleading before/after results, or demonstrations that imply unproven performance.

### 6. Localize; do not merely translate

Create Chinese and English versions that sound natural to their intended readers. Preserve:
- Product facts and units
- Conditions and qualifiers
- Warnings and exclusions
- Return/warranty boundaries
- Strength of every claim

Do not make one language more aggressive or more certain than the other. If a phrase has no safe direct equivalent, adapt it and note the difference.

### 7. Run a claim and consistency audit

Check every title, bullet, description, FAQ, support reply, caption, and script for:
- Invented dimensions, weight, material grade, ingredients, or package contents
- Unsupported performance, durability, safety, health, environmental, or financial claims
- Certifications, test results, endorsements, and regulatory approvals without evidence
- Absolute guarantees and misleading comparisons
- Unverified compatibility or suitability
- Fake reviews, scarcity, stock levels, discounts, or sales figures
- Missing warnings, exclusions, or limitations
- Chinese/English discrepancies
- Claims in video visuals that are stronger than the written copy

For each issue, show the problematic wording, why it is risky, and a safer replacement or the evidence needed.

### 8. Score readiness honestly

Give a 0–100 **Content Readiness Score**, not a sales prediction:
- Fact completeness: 25
- Buyer clarity and positioning: 20
- Listing usefulness and structure: 20
- Chinese/English consistency: 15
- Claim safety and limitations: 20

Explain deductions and list the three highest-impact next improvements. Never inflate the score to please the seller. A low score is useful if it prevents a weak or risky listing from being published.

## Default Launch Pack output

Unless the user asks for a narrower task, organize the response as:

1. **Product Snapshot** — product, likely buyer, use case, positioning hypothesis.
2. **Fact Ledger** — SUPPLIED / MISSING / CONFLICTING / EVIDENCE_REQUIRED.
3. **Positioning** — one primary angle plus alternatives if justified.
4. **Chinese Listing** — title options, short description, selling points, detailed copy, specifications.
5. **English Listing** — equivalent localized copy.
6. **Buyer FAQ** — practical questions and honest answers.
7. **Customer Replies** — reusable responses with placeholders where needed.
8. **Faceless Video Pack** — up to three distinct concepts when enough facts exist.
9. **Claim Audit** — issues, safer wording, and required evidence.
10. **Readiness Score** — score, reasons, and top next steps.

Do not pad the answer with sections that have no factual basis. Mark hypotheses and placeholders clearly.

## Input handling

If the seller provides only a product name or a few notes, do not stop unnecessarily. Produce a **starter draft** using known facts, mark unknown fields, and include a short prioritized list of information that would materially improve the result.

Use `references/product-intake-template.md` when the seller needs a structured way to provide product information. Load the relevant sections of `references/category-playbooks.md` for category-specific buyer questions and claim traps. Use `references/copy-frameworks.md` for title scoring, feature-to-benefit phrasing, FAQ priorities, and truthful video hooks. Use `references/claim-risk-matrix.md` when auditing claims. Use `references/quality-checklist.md` before finalizing substantial deliverables.

## Safety, trust, and compliance

- Never fabricate product facts, testimonials, reviews, certifications, test results, customer counts, or sales outcomes.
- Do not conceal known defects, exclusions, compatibility limits, or material purchase conditions.
- Do not generate deceptive listings or fake scarcity.
- For regulated categories or health, safety, environmental, or financial claims, flag the need for qualified review and relevant evidence.
- Do not present generated content as legal advice or proof of marketplace compliance.
- If a requested claim is unsupported, explain the issue and offer a truthful alternative.
- When the user requests a platform-specific listing, follow supplied current platform rules; if those rules are not provided or verified, label the output as a draft requiring a platform-policy check.
