# Gnuplot

For curves drawn from tabular data, use `plot 'data.tsv' using 1:2 with lines` to specify the x and y columns. Specify the delimiter, missing values, and units according to the input. For function plots, specify xrange and the sampling density. A function with singularities should be plotted in separate intervals so that line segments do not connect points across a singularity.

First use `stats` or read the table with an external tool to check the number of valid values and the extrema in the columns used. Choose the output from the list of locally available terminals. Set the terminal and its dimensions before setting the output, and close the output when finished. Deliver the script and table together so the data can be replaced or the axis ranges changed.

[Official documentation](https://www.gnuplot.info/documentation.html)
