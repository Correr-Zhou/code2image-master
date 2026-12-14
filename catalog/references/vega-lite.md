# Vega-Lite

First check the fields against one actual record. Specify temporal for times, nominal for categories, ordinal for ordered values and quantitative for continuous quantities. Use mark and encoding to express the comparison, facet to split it into panels, and layer to overlay reference lines and annotations. The two overlaid layers should share scales that have the same meaning. Set scale resolution explicitly as needed.

Deliver the specification and data. Compile the specification to Vega with the matching compiler version. Check the warnings, the order of aggregation and filtering, and the fields used in the output. Decide the level of detail before calculating means, and check the denominator for percentages by group. If a layer uses the wrong data, changing its color cannot fix the comparison.

[Official documentation](https://vega.github.io/vega-lite/docs/encoding.html)
