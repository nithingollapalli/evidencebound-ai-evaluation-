# Research plan (v0.1)

## Question
When evidence is incomplete or contradictory, how reliably can QA systems abstain instead of manufacturing an answer, while still answering supported questions with traceable citations?

## Hypotheses to test (not established findings)
- H1: An answer-every-time baseline will generate unsupported answers more often than an abstention-aware model.
- H2: A conservative model will have lower unsupported-answer risk but lower answer coverage.
- H3: Conflicting sources and distractors increase unsupported assertions relative to clean supported examples.

## Experimental design
Pre-register scoring rules; assemble synthetic and public-license documents; create a held-out evaluation set; obtain independent annotations; compare fixed prompt and model settings; report per-category results and confidence intervals; then analyze mistakes in detail.

## O-1A evidence status
Building a benchmark is professional development and might support future original research. It is not proof of a contribution of major significance. External adoption, qualified independent evaluations, publications, and verifiable impact would need separate documentation.
