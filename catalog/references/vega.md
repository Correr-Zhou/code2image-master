# Vega

Give the raw and derived tables separate names. Filter and aggregate in the data transforms. Have scales take their domains from the tables actually used, and use fields and scales to position the marks. Store interaction state in signals. For example, a signal can hold a brushed interval so that the filtered table updates as the selection changes.

Parse the specification to create a View. After data or signals change, wait for `runAsync()` to finish, then use `view.data(name)` to check the derived row count and sample values. You can use `toSVG()` for static vector output. To deliver an interactive view, you must include the specification, dependencies and data. If a group of marks disappears, first check the fields and whether the filter and scale domain include that group.

[Official documentation](https://vega.github.io/vega/docs/view/)
