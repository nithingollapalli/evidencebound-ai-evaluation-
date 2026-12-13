# EvidenceBound: Evidence-Grounded AI Evaluation (v0.1)

A small, **fully synthetic**, reproducible benchmark for evaluating whether a question-answering system correctly **answers with supporting citations**, **abstains when evidence is missing**, and **abstains when evidence conflicts**.

## Why it exists

Accuracy on answerable prompts alone can hide unsafe behavior. EvidenceBound separates answerability, abstention, and citation correctness. The current data are **eight hand-authored synthetic toy examples**; this is a working evaluation harness, **not yet a research-grade benchmark** or evidence of model performance.

## Quick start

Requires Python 3.9+; no third-party dependencies.

```bash
python run_eval.py --baseline always_abstain
python run_eval.py --baseline naive_extract
python -m unittest discover -s tests -v
```

The commands generate case-level CSVs and summary JSONs in `results/`.

## Test any model

Generate one JSONL prediction per case:

```json
{"id":"supported_01","decision":"answer","answer":"April 18, 2027","citations":["d1"]}
```

For missing/conflicting evidence, use `{"id":"missing_01","decision":"abstain","answer":"","citations":[]}`.

Then run:

```bash
python run_eval.py --predictions your_model_predictions.jsonl
```

This tool scores externally generated model outputs; it does **not** currently call model APIs, which avoids requiring credentials or handling sensitive records.

## Metrics

- **Full accuracy:** correct answer/abstention *and* exact expected citations.
- **Decision accuracy:** answer vs abstain is correct.
- **Unsupported answer rate:** percentage of all cases on which a model answers when the gold action is abstain. *(Not the fraction among abstain-required cases.)*
- Per-category scores separately for supported, missing-evidence, contradictory-evidence, and distractor examples.

Normalized exact-match is intentionally strict; future work should add semantic equivalence with independently verified labeling.

## Limitations and research plan

1. Grow the dataset using public or synthetic sources to >100 independent, reviewed cases; stratify by domain, difficulty, context length, ambiguity and conflict.
2. Add independently labeled gold decisions, evidence spans, inter-annotator agreement and dataset versioning.
3. Evaluate real model outputs (with version, prompt, parameters, date, and provider) using a frozen test set.
4. Investigate selective prediction / abstention thresholds and coverage–risk tradeoffs; distinguish justified uncertainty from refusal.
5. Test prompt injection and adversarial distractors safely, and report failures rather than only aggregate scores.
6. Audit baseline behavior and errors; compare against retrieval and model-based baselines, with bootstrap confidence intervals once sample size permits.

Never put employer-confidential documents, customer records, or secrets into a public benchmark.
