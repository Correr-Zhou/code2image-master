# After sunset, the square stayed hot

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Use Python 3 with Pillow 11.1.0. From this directory, run:

```sh
python3 -m pip install -r requirements.txt
python3 render.py --output final.png
```

The renderer opens the four licensed TrueType faces listed on the artwork page directly. Original output is a 2560 × 1440 RGB PNG. The authoring environment used Pillow 11.1.0 with FreeType 2.13.2.

The input series and their origin are in `evening.csv` and `DATA.md`. The renderer takes marker locations, first-below-threshold events, starting difference, comparison values and elapsed time from the data. The temperature scale, threshold, headline, deck, dimensions and inks are in `parameters.json`. Coordinates in `render.py` control typography, plot and narrative layout. Keep the three event columns far enough apart for their individual notes when changing the series. The composition is designed for a shared warm start, then an earlier riverside crossing and a later inland crossing on the same evening.

To try another series or settings file, pass `--data path/to/series.csv` or `--parameters path/to/settings.json`.
