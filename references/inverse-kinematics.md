# Place a limb with inverse kinematics

Set the shoulder or hip (`root`), lengths of the two limb segments, and where the wrist or ankle should land (`target`). The `pole` is a point on the side toward which the elbow or knee should bend. Place it off the root–target line. Derive contact targets from the same geometry used to draw the object or support, allowing for the distance from wrist to palm or ankle to sole.

Set the segment lengths from the figure's [neutral proportions](drawing-foundations.md#human-figure-proportions) before solving. Use those lengths for both sides of the same figure unless its design calls for asymmetry. Keep them fixed as you explore poses. When a contact is out of reach, adjust stance, root locations or target positions first.

The bundled [Python solver](../scripts/constraints.py) uses the standard library. Give each chain its own ID and use one unit throughout. A side view can lie entirely in the XZ plane with Y = 0. A local plane suffices when the intended limb pose has little foreshortening. In direct 2D, derive the projected lengths from the established proportions and give the chain local depth when foreshortening is important. A repeated pose can share a solution scaled or placed with the figure.

Save this example as `pose-input.json`. The shoulder, wrist target and elbow hint are in centimetres, with Z increasing upward.

```json
{"ik":[{"id":"arm","root":[0,0,50],"target":[35,0,40],"pole":[5,0,10],"lengths":[26,24]}]}
```

Run from the artwork working directory. Replace `<skill-directory>` with the directory containing the loaded `SKILL.md`. The input and output paths below belong to the artwork.

```sh
python3 "<skill-directory>/scripts/constraints.py" pose-input.json -o pose.json
```

Read `pose["ik"]["arm"]`. Its `root`, `joint` and `end` are the shoulder, elbow and wrist. If `reachable` is false, `end` is clamped and `residual` measures the remaining gap. Map all three points using the chosen camera or the direct drawing's local coordinates. Build the painted contours, strokes or masses around them. This Pillow example draws a sleeve in the XZ plane.

```python
arm = pose["ik"]["arm"]
points = [(origin_x + scale * arm[k][0], floor_y - scale * arm[k][2])
          for k in ("root", "joint", "end")]
draw.line(points, fill=ink, width=sleeve_width, joint="curve")
```

Keep the input and solved values with the native drawing source so a rerun uses the same joints. A construction overlay can project those points over the study. Check the clean render for readable proportions, silhouette, overlap and apparent weight. This geometric solve checks reach for a static pose. Balance, forces and motion require separate reasoning.

## Optional rigid-box clearance

To check a static object's orientation against fixed solids, the same command accepts a `boxes` list, alone or alongside `ik`. Each box has a fixed center, full local XYZ dimensions, candidate yaw angles in degrees and one or more axis-aligned solid slabs. Pitch, roll and minimum clearance default to zero.

```json
{"boxes":[{"id":"block","center":[0,0,2],"size":[4,2,2],"preferred_yaw":15,"yaw_range":[0,45],"yaw_step":5,"slabs":[{"id":"shelf","min":[-5,-4,0],"max":[5,4,1]}]}]}
```

`pose["boxes"]["block"]` reports `feasible`, the sampled `yaw`, world `corners` and signed `clearance`. A zero gap means contact and a negative gap means overlap. Use the chosen corners or axes in the drawing when its construction depends on this placement.
