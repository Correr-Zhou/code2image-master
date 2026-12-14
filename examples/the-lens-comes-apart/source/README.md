# Hand-cranked harbor signal lamp

[Shared font files · 共享字体](../README.md#shared-fonts--共享字体)

Use CPython 3.12, a POSIX C compiler available as `cc`, and the two libraries pinned in requirements.txt. No external renderer, browser, image assets or font download is needed. The included DejaVu Sans file is distributed under the accompanying license.

```sh
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python3 lamp.py lamp.png
```

Edit the assembly offsets, camera azimuth/elevation/roll in degrees, bolt-circle angles, part labels, sRGB palette and image width in parameters.json. The requested release uses the default 16:9 canvas. Re-run the command to rebuild the assembly plate. The model in lamp.py is in common assembly coordinates, with X increasing from the crank toward the lens, Z upward and units relative to the barrel. `--assembled --no-labels` returns the parts to zero explosion. `--study --width 1280` makes a faster simplified render. The crank offset runs along the negative Y axis and the three forward groups move along X. Retaining-hole centers share a bolt circle in the frame and lens. The C routine interpolates the Python-authored triangles, smooth normals (through vertex shading) and depth. It compiles into a temporary directory on every run.
