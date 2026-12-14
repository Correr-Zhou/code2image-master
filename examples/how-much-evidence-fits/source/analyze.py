"""All chart values are recomputed from paired passage orders in questions.csv."""
import csv
import json
from collections import Counter
from pathlib import Path
from make_data import build as build_questions

ROOT = Path(__file__).resolve().parent
METHODS = ('keyword_order', 'reranked_order')
BUDGETS = [1,2,4,8]
TYPES = ['Fact lookup', 'Paraphrase', 'Comparison']


def analyze(selected=4):
    if selected not in BUDGETS:
        raise ValueError(f'Choose one of the plotted passage budgets: {BUDGETS}')
    try:
        with (ROOT/'questions.csv').open(newline='') as stream:
            rows = list(csv.DictReader(stream))
    except FileNotFoundError:
        rows = build_questions()
    assert len(set(q['question_id'] for q in rows)) == len(rows)
    assert len(set(q['fictional_document'] for q in rows)) == len(rows)
    for q in rows:
        pool = q['candidate_pool'].split()
        for m in METHODS:
            order = q[m].split()
            assert len(pool) == len(order) == len(set(pool)) == 16 and set(order) == set(pool)
    def hit(q,m,k):
        return q['gold_passage'] in q[m].split()[:k]
    total = len(rows)
    by_budget = [[sum(hit(q,m,k) for q in rows) for k in BUDGETS] for m in METHODS]
    by_type = [[sum(hit(q,m,selected) for q in rows if q['question_type']==t) for t in TYPES] for m in METHODS]
    n_by_type = [sum(q['question_type']==t for q in rows) for t in TYPES]
    misses = [q for q in rows if not hit(q,METHODS[1],selected)]
    causes = Counter()
    for q in misses:
        if q['gold_passage'] not in q['candidate_pool'].split():
            causes['Outside pool'] += 1
        else:
            cause = {'Namesake document':'Name collision','Superseded edition':'Wrong edition'}[q['reranked_top1_label']]
            causes[cause] += 1
    counts = [causes[k] for k in ('Name collision','Wrong edition','Outside pool')]
    assert sum(counts) == len(misses)
    assert all(sum(by_type[i]) == by_budget[i][BUDGETS.index(selected)] for i in range(2))
    return dict(n=total, budgets=BUDGETS, methods=METHODS, by_budget=by_budget, types=TYPES,
                n_by_type=n_by_type, by_type=by_type, selected=selected, miss_counts=counts,
                recovered=sum(not hit(q,METHODS[0],selected) and hit(q,METHODS[1],selected) for q in rows),
                lost=sum(hit(q,METHODS[0],selected) and not hit(q,METHODS[1],selected) for q in rows))

if __name__ == '__main__':
    print(json.dumps(analyze(), indent=2))
