# Techniques for data dashboard design

## Lay out the dashboard around an answerable question

Choose a task for the reader, such as finding the region with the lowest completion rate this month. Use the actual data fields to list each region's completed amount, target amount, and reporting period. Rank the regions by dividing each region's completed amount by its own target. For the aggregate completion rate, divide the total completed amount by the total target. Flag a zero denominator or missing data. State the period and how the metric is calculated in the title area. Place the aggregate near the breakdown that supports it, and leave room to keep the items being compared in view.

If the question is “Which region contributes the most to the overall shortfall?”, account for the size of each region's target. For example, take a completion rate of 100% in every region as the benchmark. A region's contribution to the overall shortfall, in percentage points, equals its (target amount − completed amount) divided by the total target amount, multiplied by 100. The regional contributions should add up to the overall shortfall. Show a negative contribution for a region that exceeds its target. Ranking by this value prevents a small region's low completion rate from being mistaken for the largest shortfall in absolute terms.

## Set the scale for each comparison

Use an ordered horizontal axis for changes over time. For rankings, you can use bars that start at zero and are sorted by value. Give small multiples a shared numeric domain wherever their values can be compared across panels. If you compress the vertical axis of a trend chart, show the ticks and range clearly. Keep a zero reference line on charts that include negative values. Break the line at gaps in time or annotate them. You can label key series directly. Show units and percent signs with the title, ticks, or readings, and keep the meaning of each color consistent across views.

## Check the finished layout with extremes, long names, and gaps

Try the longest category name, the highest and lowest values, one missing item, and a tied ranking at the edges of the layout. Check whether labels cover the ends of lines or units get cut off. Check one total, one ratio, and one anomaly against the original values. If every card draws equal attention, reduce the size of the supporting summaries and enlarge the comparison chart that answers the main question. If alerts rely on red and green alone, add shapes or explicit status labels.
