# ggplot2

First establish what each row in the data represents. Then map fields in `aes()` and set constant colors outside the mapping. You can use `geom_bar()` to count observations in each category. If the table already contains the bar heights, use `geom_col()`. When comparing groups across facets, choose fixed or free scales according to the comparison you want to make. Across facets, use the same legend color wherever it carries the same meaning.

Call `ggplot_build()` to inspect the row count, groups, and mapped heights in each layer after transformation. Check the stacking and the denominator used for percentages. Deliver the R script and data. For reproducibility, specify the plot object, dimensions, and units explicitly in `ggsave(plot=p, ...)`. Whether text in SVG or PDF remains editable depends on the graphics device and fonts.

[Official documentation](https://ggplot2.tidyverse.org/reference/geom_bar.html)
