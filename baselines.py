"""Two transparent baselines, one deliberately unsafe, one conservative.
These are not LLMs; they make it possible to validate the evaluation harness.
"""
import re


def always_abstain(case):
    return {'decision':'abstain','answer':'','citations':[]}


def naive_extract(case):
    """A deliberately simplistic phrase extractor; not safe for operational use."""
    patterns = [r'filing deadline is ([^.]+)',r'inspections occur ([^.]+)',r'audit is due ([^.]+)',
                r'(\w+) sites were inspected',r'(\w+) pumps were replaced']
    for d in case['documents']:
        for p in patterns:
            match = re.search(p, d['text'], re.I)
            if match:
                return {'decision':'answer','answer':match.group(1).strip(),'citations':[d['id']]}
    return always_abstain(case)

BASELINES={'always_abstain':always_abstain,'naive_extract':naive_extract}
