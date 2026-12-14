# The Room That Holds the Tide

The native painting is generated from the Python modules in this directory. All visible forms, textures, lettering-free hardware and water marks are constructed at render time.

Use CPython 3.12.3 and the pinned packages in requirements.txt. From this directory run

```sh
python -m pip install -r requirements.txt
python paint.py --output final.png
```

The default output is 2560 × 1440. Use `--width 1280` for a quicker working proof. `--params other.json` loads another parameter file.

## Editing

- **parameters.json** sets the camera, room dimensions, mirror proportions and height, principal pigments, marine light strength and deterministic seed. Distances are metres. Camera focal length is measured in frame widths and its principal point is given as fractions of the frame.
- **geometry.py** holds camera projection, the five room-plane intersections, the mirror outline and the hinged door. The virtual sea horizon follows the eye height.
- **ocean.py** contains the Bézier wave section, the receding sections of its hollow, its foam and spray, and the water and sky paint.
- **hall.py** and **joinery.py** construct the trim, doors, wood, wallpaper, silvered mirror and light on each receiver.
- **furnishings.py** contains editable profiles, control points and meshes for the folded house linen, turned bench, glass lamp, knob, key and fob.
- **pigment.py** supplies seeded pigment fields and curve interpolation. **paint.py** assembles the surfaces and lays down the final dry paint and paper tooth.

Changing the mirror or camera also changes the composition and light. Small parameter adjustments retain the framing closest to the delivered painting.
