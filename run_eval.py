#!/usr/bin/env python3
"""Run synthetic QA benchmark with built-in baselines or a JSONL predictions file."""
import argparse, csv, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'src'))
from evidencebound.metrics import evaluate_case,summarize
from evidencebound.baselines import BASELINES


def load_jsonl(path):
    with open(path,encoding='utf8') as f:
        return [json.loads(line) for line in f if line.strip()]


def run(cases, predictions):
    expected={c['id'] for c in cases}
    if len(expected)!=len(cases):raise ValueError('Duplicate case IDs')
    if set(predictions)!=expected:raise ValueError(f'Predictions mismatch: missing {expected-set(predictions)}, extra {set(predictions)-expected}')
    return [evaluate_case(c,predictions[c['id']]) for c in cases]


def main():
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--baseline',choices=sorted(BASELINES))
    group.add_argument('--predictions',type=Path)
    parser.add_argument('--cases',type=Path,default=ROOT/'data/cases.jsonl')
    parser.add_argument('--out',type=Path,default=ROOT/'results')
    args=parser.parse_args()
    cases=load_jsonl(args.cases)
    if args.baseline:
        predictions={c['id']: BASELINES[args.baseline](c) for c in cases}
        label=args.baseline
    else:
        vals=load_jsonl(args.predictions)
        if len({x['id'] for x in vals})!=len(vals):raise ValueError('Duplicate prediction IDs')
        predictions={v['id']:v for v in vals}; label=args.predictions.stem
    rows=run(cases,predictions)
    summary=summarize(rows)
    args.out.mkdir(parents=True,exist_ok=True)
    with (args.out/f'{label}_case_scores.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (args.out/f'{label}_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
