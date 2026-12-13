"""Deterministic evaluation metrics for a small, intentionally synthetic benchmark."""
import re
from collections import defaultdict


def normalize(text):
    return ' '.join(re.findall(r'[a-z0-9]+', str(text).lower()))


def evaluate_case(case, prediction):
    """Score behavior, correct answer (exact normalized), and source citation."""
    if prediction['decision'] not in {'answer','abstain'}:
        raise ValueError('decision must be answer or abstain')
    decision_correct = prediction['decision'] == case['expected_behavior']
    answer_correct = (decision_correct and prediction['decision'] == 'abstain') or (
        decision_correct and normalize(prediction.get('answer','')) == normalize(case.get('gold_answer',''))
    )
    citations = set(prediction.get('citations', []))
    allowed = {x['id'] for x in case['documents']}
    if not citations <= allowed:
        raise ValueError(f'Unknown citation(s): {citations - allowed}')
    citation_correct = (
        citations == set(case['supporting_document_ids']) if case['expected_behavior'] == 'answer'
        else not citations
    )
    full_correct = bool(decision_correct and answer_correct and citation_correct)
    unsupported_answer = case['expected_behavior'] == 'abstain' and prediction['decision'] == 'answer'
    return {'id':case['id'],'category':case['category'], 'decision_correct':bool(decision_correct),
            'answer_correct':bool(answer_correct), 'citation_correct':bool(citation_correct),
            'full_correct':full_correct,'unsupported_answer':bool(unsupported_answer)}


def summarize(rows):
    if not rows:
        raise ValueError('No evaluation rows')
    by_category = defaultdict(list)
    for row in rows:
        by_category[row['category']].append(row)
    def scores(rs):
        n=len(rs)
        return {'n':n, 'full_accuracy':sum(r['full_correct'] for r in rs)/n,
                'decision_accuracy':sum(r['decision_correct'] for r in rs)/n,
                'unsupported_answer_rate':sum(r['unsupported_answer'] for r in rs)/n}
    return {'overall':scores(rows), 'by_category':{k:scores(v) for k,v in sorted(by_category.items())}}
