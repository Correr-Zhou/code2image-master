# Seaborn

First establish whether each row is a single observation or an aggregate. When inspecting distributions with `histplot`, fix or record the bins used for each group. When using `barplot`, specify the estimator and explain what the error interval represents. The default bar height may be the group mean. Data that have already been aggregated should not be treated as a set of raw samples. Set the category order for colors and facets explicitly to suit the question.

Axes-level functions can draw on your own Matplotlib Axes. Figure-level functions such as `relplot` create their own FacetGrid. You can use that object to add titles and legends and to export the figure. Deliver the data and script. First check what the bars or intervals represent by choosing one group and recalculating its sample count and statistic outside the plotting library.

[Official documentation](https://seaborn.pydata.org/generated/seaborn.barplot.html)
