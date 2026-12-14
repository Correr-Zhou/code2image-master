# Plotly

Represent each series as a trace and use `Plotly.newPlot` to pass data and layout to the designated DOM container. When sharing x and y axes or using facets, specify which axes each trace uses. The hovertemplate can display the original units and group name. Whether to connect lines across missing observations is a decision about the data. Check the times and gaps first.

Keep the traces, layout and HTML entry point that loads the dependencies. For an interactive plot, you can call `Plotly.react` after changing the data. Before delivering a static plot, check the trace types. Some vector exports embed WebGL layers as raster fragments. First check the point count, axis IDs and coordinate ranges for each series in the configuration.

[Official documentation](https://plotly.com/javascript/plotlyjs-function-reference/)
