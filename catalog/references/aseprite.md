# Aseprite

Put stationary and moving parts on separate layers, use tags to mark animation ranges, and set the duration of each frame. Each layer in a frame corresponds to one cel. For work with a limited palette, choose the color table and the transparent palette index first. When exporting an atlas, save the texture together with the frame rectangles, tags and timing so the runtime can reconstruct the motion.

Keep the .aseprite file and the script used to generate the artwork. If Aseprite is installed, you can use batch mode to list frame tags or layers, or inspect the JSON frame by frame to check names, dimensions, durations and trim offsets. If stray colors appear along edges, check the interpolation method and the palette. The delivered image should use the agreed integer scale factor.

[Official documentation](https://www.aseprite.org/docs/cli/)
