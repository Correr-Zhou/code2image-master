# Graphviz

Give nodes stable IDs first, then assign readable labels separately. Use `digraph` and `dot` to lay out a directed hierarchy. Set `rankdir` first. You can use rank=same to align nodes at the same level. For edges that represent only an additional relationship, you can set constraint=false to keep them from pushing adjacent ranks apart. When using custom connection points, check that each port name belongs to the corresponding node.

`dot -Tplain graph.dot` can output node centers, widths, heights, and edge control points for programmatic inspection. The default unit of length is the inch. Use the output to count nodes and check connections. Deliver the DOT source and the required exports. Rerun the layout even after a text-only change, because label dimensions affect node width.

[Official documentation](https://graphviz.org/docs/outputs/plain/)
