# Bokeh

To highlight the same samples in two plots, put equal-length columns in a single `ColumnDataSource` and have the glyphs in both plots reference that object. Sharing the x-axis range alone synchronizes zooming. To synchronize point selections as well, share the data source or explicitly map the row indices. Include units in hover tooltips and leave columns that readers should not see out of the published data.

A static page can use standalone HTML and JavaScript callbacks. To run Python in response to interactions, deploy Bokeh Server. First check the column lengths, selected indices and axis ranges. Swap the order of two representative samples, then use stable identifiers to confirm that linked selections still point to the same objects. Deliver the Python code and data. For offline HTML, choose dependencies that can be loaded along with the file.

[Official documentation](https://docs.bokeh.org/en/latest/docs/user_guide/basic/data.html)
