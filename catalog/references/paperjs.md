# Paper.js

To construct a cutout from two outlines and keep the curve nodes movable, start with `paper.setup(canvas)`. Add `Segment` objects to each `Path`. Each segment’s `point` is its anchor, and `handleIn` and `handleOut` are vectors relative to that anchor. After setting `closed = true`, you can use `unite`, `subtract` or `intersect` to produce a result and keep the original operands in a separate layer or data model.

Use `project.exportJSON()` to save the project structure and `project.exportSVG({asString:true})` to output a vector document for downstream use. A Boolean operation may return a `CompoundPath` with multiple subpaths. The design data should retain both the operands and the order of operations so you can readjust the cutout width.

If subtraction leaves a thin gap or removes an entire region, check `closed`, `bounds` and `getIntersections(other).length` for the two inputs. The intersection count can be zero when one path completely contains the other. Use `contains(point)` to distinguish containment from separation. If you accidentally use absolute coordinates for the handles, printing the handle lengths directly from the model will reveal the discrepancy.
