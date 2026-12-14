"""Generate a frozen, fictional cohort with paired constructed retrieval ranks."""
import csv
import itertools
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEED = 84194
# Cumulative gold passage hits out of 80 at k = 1, 2, 4, 8.
DESIGN = {
    'Fact lookup': ([42, 53, 64, 71], [49, 60, 68, 74]),
    'Paraphrase': ([20, 32, 44, 59], [34, 48, 64, 70]),
    'Comparison': ([18, 28, 36, 50], [30, 41, 60, 66]),
}
STEMS = ['Alder', 'Birch', 'Cedar', 'Dune', 'Elm', 'Flint', 'Grove', 'Heath', 'Iris', 'Juniper']
ENDINGS = ['Basin', 'Field', 'Gate', 'Harbor', 'Lake', 'Point', 'Ridge', 'Vale']
FORMATS = ['schedule', 'service note', 'operations ledger']
PROMPTS = [
    'What is the inspection interval in the current {}?',
    'How often does the current {} say equipment should be checked?',
    'How much shorter is the inspection interval in the current {} than in its earlier edition?',
]
CAUSES = ['Name collision', 'Wrong edition', 'Outside pool']
FIELDS = ['question_id', 'question_type', 'fictional_document', 'question', 'gold_passage',
          'gold_text', 'candidate_pool', 'keyword_order', 'reranked_order', 'reranked_top1_label']


def build():
    rng = random.Random(SEED)
    rows = []
    for group, (qtype, (kw, rr)) in enumerate(DESIGN.items()):
        names = [f'{a} {b} {FORMATS[group]}' for a, b in itertools.product(STEMS, ENDINGS)]
        latent = [rng.random() for _ in names]
        # Fixed-pool absence agrees across methods; other ranks vary within-pair.
        outside = set(sorted(range(80), key=latent.__getitem__, reverse=True)[:[2, 3, 5][group]])
        def place(hits):
            idx = sorted(set(range(80))-outside, key=lambda i:latent[i] + rng.gauss(0, .15))
            ranks = [0]*80
            for j,i in enumerate(idx):
                bounds = next((lo,hi) for n,lo,hi in zip([*hits,80], [1,2,3,5,9],[1,2,4,8,16]) if j < n)
                ranks[i] = rng.randint(*bounds)
            return ranks
        k_ranks, r_ranks = place(kw), place(rr)
        for i, title in enumerate(names):
            qid = f'Q{len(rows)+1:03}'
            gold = qid + '-G'
            pool = [qid + f'-D{j:02}' for j in range(1, 17)]
            if i not in outside:
                pool[-1] = gold
            def ordered(rank):
                distractors = [d for d in pool if d != gold]
                rng.shuffle(distractors)
                if rank:
                    distractors.insert(rank-1, gold)
                return distractors
            interval = 3 + rng.randrange(10)
            gold_text = f'Current inspection interval: {interval} days. Previous edition: {interval+2} days.'
            rows.append(dict(zip(FIELDS,[qid,qtype,title,PROMPTS[group].format(title),gold,gold_text,
                                         ' '.join(sorted(pool)), ' '.join(ordered(k_ranks[i])),
                                         ' '.join(ordered(r_ranks[i])), ''])))
    in_pool_misses = [r for r in rows if r['gold_passage'] in r['candidate_pool'].split() and
                      r['gold_passage'] not in r['reranked_order'].split()[:4]]
    rng.shuffle(in_pool_misses)
    assert len(in_pool_misses) == 38
    for i,r in enumerate(in_pool_misses):
        r['reranked_top1_label'] = 'Namesake document' if i < 24 else 'Superseded edition'
    for r in rows:
        top = r['reranked_order'].split()[0]
        if top != r['gold_passage'] and not r['reranked_top1_label']:
            r['reranked_top1_label'] = rng.choice(['Namesake document', 'Superseded edition'])
    return rows

if __name__ == '__main__':
    with (ROOT/'questions.csv').open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(build())
