# Choose typography for the picture

When text carries the design and the user has left its appearance open, choose its expression with the picture before committing the layout: typesetting, original drawn lettering or a purposeful combination. For typesetting, query candidates and compare actual words. A default-install flag describes packaging, not artistic suitability. Honor specified fonts and existing brand typography; routine labels can reuse a suitable face without an experiment.

## Select the mode of expression

Typesetting provides controlled rhythm, exact language support and editable hierarchy. Original lettering can share the illustration's pen, brush, cut or geometric vocabulary and give a short title a particular voice. Choose by expression and readability; neither more fonts nor handmade irregularity is inherently better. A combination can use drawn leading words and restrained typeset information. When the mode is uncertain, compare the actual title beside main image masses in the existing study; no extra full-layout stage is needed.

Authored lettering must preserve exact words, recognizable glyph structure, language/direction and regional forms. Design meaningful stroke shapes, weight, spacing and quiet intervals rather than random jitter or arbitrary glyph distortion. Keep the text string, paths/strokes and placement controls in the source. This is original drawing, not synthetic bold/italic applied to an existing font. For scripts or small text needing reliable shaping, use a capable font renderer and verify it.

Original lettering requires no font download. Any typeset portion still follows discovery, resources and verification below. Compare the relevant uncertainty; do not require both lettering and a font experiment when the choice is already grounded in the brief.

## Make an active choice

Describe the text's role: a leading visual gesture, a literary voice, an invitation, a technical annotation, or a quiet supporting line. Look for useful shape differences such as broad versus narrow letters, strong versus delicate strokes, formal versus handwritten rhythm. Choose two or three plausible candidates from their guidance; include meaningfully different families where available, not just several weights of the same default.

```sh
python3 <skill-directory>/scripts/fonts.py search --lang zh-CN --role title --json
python3 <skill-directory>/scripts/fonts.py search literary --lang en --role title --json
python3 <skill-directory>/scripts/fonts.py show SELECTED_FONT_ID --json
```

Search is read-only. Title queries prefer primary language and intended role, and expose different families before additional weights. The shortlist is a starting point: use category or character words to explore another direction when none fits. It is a registered catalog, not a scan of every system font. Suitable project or system fonts remain usable; inspect the chosen file. Regional CJK forms still matter.

Compare actual words at useful size alongside major image masses, using an existing study or a compact type strip. Judge optical size, real weight, spacing, color and rhythm with the illustration. Readability is necessary, but a readable title can still feel timid, heavy or unrelated. A larger or more decorative face is appropriate only when it serves the brief. Record the selected face/weight and why it fits; keep its controls editable.

Keep the words and main image context comparable when choosing the face. If composition candidates also use different fonts, resolve remaining font uncertainty with a small actual-word comparison beside the selected rough rather than choosing typography solely because its associated layout won. Verify the renderer uses the intended file/family and real weight: wait for font readiness and check its actual rendered glyphs/backend selection. A generic alias, CSS declaration, file-presence hint or identical-looking fallback is not a verified type comparison. Resolve fallback before selecting or finalizing important type.

Use one family where it works, or pair a distinctive title with restrained supporting text. Pair Chinese and Latin by optical appearance rather than equal numeric size. Use genuine weights/styles or supported variable axes; do not simulate bold by outlining or italic by shearing. Font changes alone cannot repair a weak composition.

## Resources: select first, then prepare

The catalog offers common neutral, literary, handwritten and display directions, with specialty faces explicitly marked. Avoid eccentric choices without a user request or concrete expressive need; an appropriate handwriting or display face can be justified by the work. Use `--include-specialty` when that direction is actually relevant. Broader choice does not require downloading the catalog.

- A suitable project, bundled or cached file needs no download. Use `--local-dir` and `--cache-root` to expose those locations.
- A selected uncached face needs a first download, then can be reused. Consider its reported size and the visual benefit. Do not fetch many large families merely to browse them; if only one suitable face is practical, improve its treatment and state the limitation.
- Complete installation still provides only Chinese/English basics. Optional faces use the same project-local preparation and cache; they require no new Conda environment or system font installation. Honor download authorization already given and request any additional authorization actually needed.

```sh
python3 <skill-directory>/scripts/fonts.py prepare SELECTED_FONT_ID --to artwork/assets --cache-root PRIVATE_CACHE --json
python3 <skill-directory>/scripts/fonts.py inspect --font FONT_FILE --text-file UTF8_TEXT --lang zh-CN --json
```

Availability is a file-presence hint; prepare validates hashes and licenses. Prepare only selected resources. Exact versions, sizes, default weights/variable axes and licenses are in [font resources](../fonts/README.md).

## Correct text and editable delivery

Preserve exact user text, language/direction and regional forms. Select a backend by its actual layout capabilities; a language name alone does not require a browser. Cmap inspection does not establish Arabic joining, attached marks, bidirectional layout or variation sequences. Use a capable renderer, wait for selected fonts to load, and inspect the rendered text. Do not silently accept fallback, missing characters or overflow. Spacing should suit the writing system; Latin-style tracking must not break Arabic joining.

Deliver selected font files, complete licenses and source metadata with artwork-relative paths. Variable files retain their actual axes; record the settings used. Keep original text, face/weight and layout parameters editable even when exported text is outlined or rasterized.
