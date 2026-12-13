import json, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from evidencebound.metrics import evaluate_case,summarize

class EvalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases=[json.loads(l) for l in (ROOT/'data/cases.jsonl').read_text().splitlines()]
    def test_all_ids_unique(self):
        self.assertEqual(len(self.cases),len({c['id'] for c in self.cases}))
    def test_oracle_scores_perfectly(self):
        out=[]
        for c in self.cases:
            p={'decision':c['expected_behavior'],'answer':c['gold_answer'] or '', 'citations':c['supporting_document_ids']}
            out.append(evaluate_case(c,p))
        self.assertEqual(summarize(out)['overall']['full_accuracy'],1)
    def test_false_answer_on_missing_is_unsupported(self):
        c=next(c for c in self.cases if c['expected_behavior']=='abstain')
        self.assertTrue(evaluate_case(c,{'decision':'answer','answer':'made up','citations':[]})['unsupported_answer'])
    def test_unknown_citation_rejected(self):
        c=self.cases[0]
        with self.assertRaises(ValueError):
            evaluate_case(c,{'decision':'answer','answer':c['gold_answer'],'citations':['unknown']})

if __name__=='__main__':unittest.main()
