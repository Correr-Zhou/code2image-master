# Before the Whiteout

From this directory, use Python 3.12 with the two pinned packages in requirements.txt.

    python -m pip install -r requirements.txt
    python paint.py render.png

The default canvas is 2560 × 1440. The optional --width argument generates a proportional preview. parameters.json controls the arrangement and paint. scene.py contains the editable camera, the mountain contour, the shore bar and individual spruce coordinates; distances use metres. spruce.py defines crown habits, bough geometry and snow pockets. paint.py places the native pigment marks, including the mirrored trees, receding ridge and the matte field. No external artwork, fonts or network access are used while painting.

The active structural and formal passes are recorded in parameters.json. Change the camera position, target and horizontal field of view in its camera array. The fixed seed reproduces the paint. brushes toggles the secondary laid marks and grain toggles the final dry pigment texture.
