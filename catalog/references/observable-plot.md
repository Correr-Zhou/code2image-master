# Observable Plot

Use `Plot.plot({marks: [...]})` to combine reference lines, the main data marks and text. The layer order determines which marks cover others. Use `fx` or `fy` for faceting and fix the relevant scale domains across the panels being compared. Pass actual Date objects or numeric values so horizontal spacing reflects the underlying intervals.

Check the bin boundaries, the sample count in each bin and the facet groups. Bind annotations to the same data row and scale as the corresponding mark. Separate pixel coordinates can fall out of alignment when the plot is resized. Keep the JS and data. When delivering a static file, check whether the returned node is an SVG or a figure that wraps it with a legend and title. In the latter case, include the surrounding content.

[Official documentation](https://observablehq.com/plot/features/marks)
