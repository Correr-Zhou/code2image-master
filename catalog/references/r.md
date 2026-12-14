# R

First calculate the quantities to compare and keep their corresponding labels. Set up the coordinate system with `plot(..., type="n")`, then make the required calls to points, lines, axis or text in sequence. When sorting x, reorder y and the group labels with it so the line does not double back through time. You can use layout to manage multiple panels. Fix the ranges you need to compare across plots.

Open the pdf, svg or png device at the target dimensions and call `dev.off()` when drawing is complete to finish writing the file. Specify the units, fonts and input paths in the script. For a nonvisual check, you can print group counts, the number of missing values and the coordinate ranges. When using a log axis, list observations outside its domain separately.

[Official documentation](https://stat.ethz.ch/R-manual/R-devel/library/graphics/html/plot.default.html)
