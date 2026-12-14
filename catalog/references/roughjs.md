# Rough.js module

In Node, call `rough.generator()`. Set a seed on each shape and use `generator.toPaths(drawable)` to obtain native SVG paths from the generated strokes and fills. Preserve the JavaScript inputs and generated SVG so you can regenerate or edit the drawing. [Official Rough.js website](https://roughjs.com/) · [Official API documentation](https://github.com/rough-stuff/rough/wiki)

## Setting hatching per shape

Use `fillStyle: 'solid'` where a silhouette needs firm edges. Use `fillStyle: 'hachure'` for parallel shading and set `hachureAngle` and `hachureGap` to match the local surface. Keep `roughness` and `strokeWidth` consistent across marks that should read alike. Check reproducibility for the installed version, chosen fill mode and seed.
