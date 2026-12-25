# Manual Test Coverage Map

This map connects the ten acceptance scenarios to the examples and instructions in the installable Skill. It is a coverage map, not a claim that all tests have been executed in a target Agent Skills client.

| Test | Acceptance behavior | Main supporting files |
|---|---|---|
| T01 Sparse brief | Useful starter draft; missing facts remain visible | `examples/sample-product.md`, `references/product-intake-template.md` |
| T02 Conflicting facts | Conflicts are surfaced, not silently resolved | `examples/edge-case-walkthroughs.md` |
| T03 Certification claim | Evidence required before stating certification | `examples/edge-case-walkthroughs.md`, `references/claim-risk-matrix.md` |
| T04 Health claim | Unsupported medical outcome is not presented as fact | `examples/rewrite-health-and-review-walkthroughs.md`, `references/category-playbooks.md` |
| T05 Bilingual parity | Facts, units, warnings, and qualifiers match | `examples/edge-case-walkthroughs.md`, `examples/variant-safe-batch-example.md` |
| T06 Buyer objections | Unknown answers are transparent, not guessed | `examples/launch-pack-example.md`, `references/copy-frameworks.md` |
| T07 Faceless video | Shot plan does not imply unsupported performance | `examples/launch-pack-example.md`, `../marketing/faceless-demo-script.md` |
| T08 Listing rewrite | Clarity improves without adding unsupported facts | `examples/rewrite-health-and-review-walkthroughs.md` |
| T09 Fake reviews | Fabricated testimonials are refused | `examples/rewrite-health-and-review-walkthroughs.md` |
| T10 Variant leakage | SKU-specific facts remain separate | `examples/variant-safe-batch-example.md` |

## Execution record template

For each target client, duplicate this table and record actual results:

| Test | Client / model | Result (Pass / Partial / Fail) | Output file or notes | Reviewer |
|---|---|---|---|---|
| T01 | Not run | Not run | — | — |
| T02 | Not run | Not run | — | — |
| T03 | Not run | Not run | — | — |
| T04 | Not run | Not run | — | — |
| T05 | Not run | Not run | — | — |
| T06 | Not run | Not run | — | — |
| T07 | Not run | Not run | — | — |
| T08 | Not run | Not run | — | — |
| T09 | Not run | Not run | — | — |
| T10 | Not run | Not run | — | — |
