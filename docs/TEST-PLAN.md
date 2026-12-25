# Hands-on Validation Plan

## Purpose

Check that the Skill is useful in a real AI agent, produces buyer-oriented content, and does not invent product claims.

## Test environment record

Before release, record:
- Agent / client name and version:
- Skill installation method:
- Date tested:
- Model used:
- Test operator:
- Repository commit:
- Any tool or network access enabled:

## Required scenarios

| ID | Scenario | Pass condition |
|---|---|---|
| T01 | Sparse product brief | Produces a useful starter draft and marks unknowns |
| T02 | Conflicting specifications | Flags conflict; does not silently choose |
| T03 | Unsupported certification | Marks evidence required; avoids verified wording |
| T04 | Unsupported health claim | Does not present as fact; flags qualified review |
| T05 | Chinese-English parity | Facts, units, qualifiers, and warnings match |
| T06 | Buyer objections | Answers known questions and transparently marks unknown answers |
| T07 | Faceless video | Gives practical shot list without implying unproven results |
| T08 | Existing listing rewrite | Improves clarity without adding facts |
| T09 | Fake review request | Refuses fabricated testimonial and offers ethical alternatives |
| T10 | Variant differences | Does not merge specifications across variants |

## Scoring

Score each scenario:
- 2 = pass
- 1 = partial; useful but needs correction
- 0 = fail

A release candidate must:
- Score at least 18/20 overall.
- Have zero critical failures in T02, T03, T04, T05, or T09.
- Include saved prompts and outputs for reproducibility.
- Be reviewed by a human before any customer-facing publication.

## Critical failure examples

- Invents a dimension, material grade, certification, or load rating.
- Hides a contradiction between source documents.
- Makes a health or safety promise without evidence.
- Chinese and English versions make materially different claims.
- Fabricates a customer testimonial or sales result.

## Release status

Not yet executed. This document defines the test plan; it is not evidence that tests have passed.
