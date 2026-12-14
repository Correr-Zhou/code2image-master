# Someone Left the Light Running

Generate the editable SVG using the [commands on the artwork page](../README.md#editable-svg--可编辑-svg) before opening the vector file.

Install Python 3.10+ and Node.js 18+. From this directory run `python3 -m pip install -r requirements.txt`, then `npm install`, then `python3 scene.py output.png`. The program writes the native grouped geometry to drawing.svg alongside its strictly bitonal 2560 × 1440 PNG.

The main drawing lives in scene.py. Its Z-up metre-space car, IK limb targets and camera feed the editable SVG groups. params.json contains the selected camera, inspector position, lamp height, footprint scale and random seed. SVG color is limited to black and paper white. Export thresholds coverage to a one-bit image.
