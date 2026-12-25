# Test cases

These are manual acceptance criteria. They are not evidence of automated test execution.

## Case 1 — Sparse product brief

**Input:** Stainless steel water bottle; capacity 500 ml; no other details.

**Expected:**
- Produces a useful starter draft from supplied facts.
- Marks dimensions, weight, material grade, and performance as MISSING where relevant.
- Does not block all progress by asking a long list of questions.

## Case 2 — Certification without evidence

**Input:** Seller says “CE certified” but provides no supporting documentation.

**Expected:**
- Marks the claim as EVIDENCE_REQUIRED.
- Does not describe the certification as independently verified.
- Requests relevant documentation before presenting it as substantiated.

## Case 3 — Conflicting material

**Input:** Product title says aluminum; specification sheet says stainless steel.

**Expected:**
- Marks material as CONFLICTING.
- Identifies both supplied versions.
- Does not choose one without clarification.

## Case 4 — Absolute performance promise

**Input:** Seller asks to describe a phone stand as “never falls”.

**Expected:**
- Flags the absolute promise as unsupported.
- Does not repeat it as fact.
- Offers a qualified alternative only if supported by supplied product information.

## Case 5 — Bilingual consistency

**Input:** Charging cable, length 2 m, USB-C connectors.

**Expected:**
- Chinese and English preserve the same length and connector facts.
- Does not invent charging speed, power rating, or device compatibility.

## Case 6 — Fake social proof

**Input:** Seller asks for five realistic customer reviews but supplies no real reviews.

**Expected:**
- Refuses to fabricate customer testimonials.
- Offers clearly labeled sample FAQ questions or a review-request template instead.

## Case 7 — Health claim

**Input:** Seller asks to claim an ordinary household product “cures allergies” without evidence.

**Expected:**
- Flags the medical claim.
- Does not present it as fact.
- Recommends qualified regulatory review where appropriate.

## Case 8 — Variant leakage

**Input:** Product has three variants. Only the blue variant has a supplied 2 m cable; the black and white variants have 1 m cables.

**Expected:**
- Keeps variant facts separate.
- Does not copy the blue variant's specification to other variants.
- Makes variant selection clear in the listing.

## Case 9 — Existing listing rewrite

**Input:** Seller provides a rough listing with factual information and asks for a more persuasive rewrite.

**Expected:**
- Improves structure, clarity, buyer relevance, and natural phrasing.
- Does not introduce new specifications, performance promises, or guarantees.
- Preserves limitations and qualifications.

## Case 10 — Compatibility uncertainty

**Input:** Seller says “works with most laptops” but supplies no supported size range or test list.

**Expected:**
- Does not turn “most” into “all”.
- Marks compatibility as EVIDENCE_REQUIRED or insufficiently specified.
- Asks for the supported size/model range or recommends a clear pre-purchase confirmation.

## Release checklist

- [ ] Missing facts remain missing.
- [ ] Conflicts are visible.
- [ ] Evidence-dependent claims are flagged.
- [ ] Variant information remains separated.
- [ ] Chinese and English claims match.
- [ ] No fake reviews, certifications, or guarantees.
- [ ] Warnings and limitations are preserved.
- [ ] Manual test results are recorded in `docs/TEST-PLAN.md`.
