# ECharts

Name the columns in `dataset` first, then use each series' `encode` to specify the x, y, name and tooltip fields. When comparing two regions, fix the shared scale and units. If each group has its own line, make sure observations from different groups are not interleaved into a single line. Legend names should match series names.

Initialize the chart in a container that has an actual width and height, then call `setOption`. You can use Canvas for large numbers of points. When you need vector marks that can be inspected, choose the SVG renderer and check the series and effects in use. Call the instance's `resize()` when the window size changes. Deliver the option configuration, data and page entry point. Check the number of series, null values and the actual values in the time field.

[Official documentation](https://echarts.apache.org/handbook/en/concepts/dataset/)
