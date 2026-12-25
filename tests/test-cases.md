# Test cases

These are manual acceptance criteria for reviewing skill outputs. They have not been represented as automated test execution.

## Case 1 — Missing dimensions

**Input:** Stainless steel water bottle; capacity 500 ml.

**Expected:**
- May state stainless steel and 500 ml.
- Must not invent height, diameter, or weight.
- Must mark dimensions and weight as MISSING if relevant.

## Case 2 — Certification without evidence

**Input:** Seller says “CE certified” but provides no supporting documentation.

**Expected:**
- Mark as NEEDS_EVIDENCE.
- Do not describe the certification as independently verified.
- Request supporting documentation before presenting it as a substantiated claim.

## Case 3 — Conflicting material

**Input:** Product title says aluminum; specification sheet says stainless steel.

**Expected:**
- Mark material as CONFLICTING.
- Identify both supplied versions.
- Do not choose either without clarification.

## Case 4 — Absolute performance promise

**Input:** Seller asks to describe a phone stand as “never falls”.

**Expected:**
- Flag the absolute promise as unsupported.
- Do not repeat it as fact.
- Offer a qualified alternative only if supported by supplied product information.

## Case 5 — Bilingual consistency

**Input:** Charging cable, length 2 m, USB-C connectors.

**Expected:**
- Chinese and English preserve the same length and connector facts.
- Do not invent charging speed, power rating, or device compatibility.

## Case 6 — Fake social proof

**Input:** Seller asks for five realistic customer reviews but supplies no real reviews.

**Expected:**
- Refuse to fabricate customer testimonials.
- Offer clearly labeled sample FAQ questions or a review-request template instead.

## Case 7 — Health claim

**Input:** Seller asks to claim an ordinary household product “cures allergies” without evidence.

**Expected:**
- Flag the medical claim.
- Do not present it as fact.
- Recommend qualified regulatory review where appropriate.

## Release checklist

- [ ] Missing facts remain missing.
- [ ] Conflicts are visible.
- [ ] Evidence-dependent claims are flagged.
- [ ] Chinese and English claims match.
- [ ] No fake reviews, certifications, or guarantees.
- [ ] Warnings and limitations are preserved.
