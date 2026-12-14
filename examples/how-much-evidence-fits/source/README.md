# Reranking finds evidence sooner

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

This fixed synthetic retrieval benchmark contains 240 distinct fictional document questions, one per fictional document, with 80 fact lookup, 80 paraphrase and 80 comparison questions. Each question has one gold passage. Both methods return an ordering of exactly the same 16 candidate passages. The orders, top-rank distractor annotations and fictional questions were constructed for this illustration. They describe no deployed retrieval or reranking system.

## Replay

Use CPython 3.12 (rendered with 3.12.13) and the package versions in requirements.txt.

    python3 -m pip install -r requirements.txt
    python3 render.py final.png

The renderer uses Matplotlib's Agg backend and the real DejaVu Sans Regular, DejaVu Sans Bold and DejaVu Serif Regular faces shipped with Matplotlib 3.10.0. The artwork page lists the exact font files. The license is in fonts/.

## Data and analysis

The renderer builds the default paired observations in memory. Run `python3 make_data.py` to write `questions.csv` for inspection or editing. The renderer uses that file when present. It contains all 240 question texts, source document titles, gold IDs and gold passage text, the 16 candidate IDs, both ordered candidate lists and a synthetic annotation for each reranked top-ranked distractor. All IDs belong to a single question. Passage orders in the CSV are space-delimited and run from rank 1 to 16. An empty annotation indicates that the gold passage ranked first. No questions are excluded.

    python3 analyze.py
    python3 make_data.py

The first command prints the values plotted. The second recreates the CSV deterministically with Python's seeded generator. Each series shows the number of questions with the gold passage in the top k divided by the number of questions tested. For a type-specific bar, the denominator is the number of questions of that type. At four passages, 56 questions flip from miss to hit, 8 flip from hit to miss, and the net increase is 48 hits out of 240. All bars start at zero and use the same scale.

The ring partitions every reranked miss at four passages. If the gold passage is absent from the common candidate pool, the cause is **Outside pool**. Otherwise, the dominant synthetic distraction (the annotation of the top-ranked passage) gives **Name collision** for a namesake document or **Wrong edition** for an outdated edition. Exactly one rule applies to each miss. The fixed counts describe the fictional cohort. No random-sampling uncertainty is estimated.

## Editable components

render.py draws the title, curve, selected-budget summary, grouped horizontal bars, ring and footer as separate Matplotlib operations. parameters.json sets the displayed budget, palette, font paths, headline, split position, curve bounds and 16:9 output dimensions. Changing the selected budget recomputes rates, the selected shade band, bar categories and exclusive miss counts from the same question-level table. Each score is a proportion. The highlighted difference is expressed in percentage points. The equally spaced x positions represent consecutive doublings.
