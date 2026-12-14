# Font resources

`manifest.json` registers exact files, hashes, source versions, licenses, region/script metadata and default-install choices. Complete setup prepares only Noto Sans SC and DejaVu Sans. Japanese, Korean and Arabic resources remain on demand; Latin extensions and Cyrillic can reuse an existing suitable font. Font presence does not prove language layout.

`catalog.json` records commonness, category, language and region, text roles, aesthetic tags and pairing suggestions. It lists 31 font resources across 25 families for eight languages. Different static weights count as separate resources. A variable font counts as one resource. Suitable project and system fonts can also be used.

These fonts are available on demand. The current manifest pins their upstream font binaries and SIL Open Font License texts. The catalog records verified representative character coverage and assigns preferred languages independently of that coverage.

The interactive workbench also ships with a small set of common fonts. [Workbench font library · 工作台常用字体](../runtime/workbench-fonts/README.md)

| Primary language | Added families and resources |
| --- | --- |
| Simplified Chinese | Ma Shan Zheng Regular for brush lettering |
| Japanese | Shippori Mincho Regular and Bold, and Zen Maru Gothic Regular for rounded display text |
| Korean | Gowun Batang Regular and Gowun Dodum Regular for serif and sans treatments |
| Arabic | Amiri Regular and Bold for Naskh text, and Lalezar Regular for display |
| Russian | Golos Text with a variable weight axis from 400 to 900, and PT Serif Regular and Bold |

The catalog also includes these on-demand resources:

| Family | Suggested direction | Registered languages |
| --- | --- | --- |
| LXGW WenKai GB Lite | Relaxed, literary Chinese handwriting | Simplified Chinese, English |
| ZCOOL XiaoWei / 站酷小薇体 | Compact literary Chinese display serif | Simplified Chinese, English |
| ZCOOL QingKe HuangYou | Narrow rounded geometric titles | Simplified Chinese, English |
| ZCOOL KuaiLe | Deliberately playful, irregular titles; specialty opt-in | Simplified Chinese, English |
| Inter | Clear contemporary sans | English, Spanish, French |
| Lora | Literary/editorial serif | English, Spanish, French |
| Libre Baskerville | Classical serif | English, Spanish, French |
| Caveat | Informal handwriting | English, Spanish, French |
| Bebas Neue | Condensed uppercase display | English, Spanish, French |

These are selection directions, not a claim that one face suits every work in a category. All nine selected files are static Regular faces with actual OS/2 weight 400. KuaiLe is marked `common: false` and requires `--include-specialty`; none of the additions is a default installation resource. The verified files total 30,655,984 bytes, but normal artwork preparation fetches only selected missing resources. Font binaries are cached on demand rather than committed with this directory.

```sh
python3 scripts/fonts.py search serif --lang zh-CN --role title --json
python3 scripts/fonts.py search literary --lang en --role title --json
python3 scripts/fonts.py show noto-sans-sc-bold --json
python3 scripts/fonts.py inspect --font path/to/font.ttf --text-file text.txt --lang ar --json
python3 scripts/fonts.py prepare noto-sans-arabic-regular --to artwork/assets --cache-root path/to/private-cache --json
```

Search/show never download or install resources. Search returns a small filtered shortlist, resource sizes and file-presence hints for project, bundled or cached files; prepare remains responsible for hash/asset validation. Title searches prefer the primary design language and intended title role, then resource convenience, and expose distinct families before additional weights of one family. They do not prefer a face merely because it is a default installation resource. Optional `preferredLanguages` and `preferredRoles` refine the broader coverage/role lists; catalog validation checks that each is a subset. Search by character or category when the first shortlist does not fit; ranking is not an aesthetic verdict.

Pass `--local-dir` for an existing project asset directory and `--cache-root` for a non-default cache. An empty regional-language match is not replaced with another CJK region. Prepare selected faces, not every search result. An already verified cache avoids repeated downloads. The full installer still prepares exactly two Chinese/English defaults: Noto Sans SC Regular and DejaVu Sans Regular.

Inspect reads a single-face TTF/OTF font and reports cmap coverage. Controls and variation selectors are recorded separately; shaping and sequence support remain unmeasured. Missing glyphs are an inspection result, not a failed inspection command. Corrupt/missing fonts fail. Fonts and text are not normalized or silently rewritten.

Prepare checks font and license SHA-256, validates a font file on first preparation, and atomically publishes a project-local directory with the selected font, license and `source.json`. Verified cache or declared bundled resources can be reused. Foreign/changed targets are preserved; concurrent writers get a busy result. It does not register system fonts. Copy only selected resources into source delivery; interpreter/cache/installed bundle paths are local execution hints.

Bundled Simplified Chinese uses the unmodified Noto Sans SC 2.004-H2 Google Fonts distribution under the Noto CJK SIL Open Font License. Bundled DejaVu Sans 2.35 uses Matplotlib's unmodified distribution and its accompanying license. JP/KR use pinned Noto CJK 2.004 OTF files. Arabic uses the pinned official Google Fonts Noto Sans Arabic variable font at its Regular default. The manifest records its axes, exact source URLs and byte sizes.

The additional Noto Sans SC Bold 2.004-H2 and Noto Serif SC Regular 2.003-H1 are unmodified full TTF files from versioned Google Fonts URLs. Bold reuses the Noto CJK license declaration; Serif retains the pinned Google Fonts family OFL file. DejaVu Sans Bold / Serif Book / Serif Italic use Matplotlib v3.10.0's unmodified 2.35 files and full DejaVu license. Font metadata and hashes identify the exact files. Check actual text in the selected renderer for proper layout.

The font manifest contains the exact upstream sources, names, sizes and SHA-256 hashes for these families. Use a Cyrillic family such as DejaVu for Russian.

Runtime backend choice depends on the text and existing capabilities. Pillow may cover straightforward layouts or complex scripts when its build has the appropriate shaping support. Browser FontFace/layout is another option. Font loading, cmap coverage, shaping/bidi, wrapping/overflow and actual final readability require separate observations. This directory does not claim all language/platform combinations are validated.
