# Krita

Get the Document through Krita's Python plug-in host and create meaningful groups and paint layers under rootNode. Before writing a block of pixels, check the color model, channel depth, region size, and byte order. The same buffer cannot be used as-is for layers with different bit depths. Brush presets and pixel writes use different interfaces.

Save the KRA file and export the required flattened format separately. A plug-in can traverse the layer tree, check layer names, visibility, offsets, and color profiles, and wait for document operations to finish. Keep shadows and text on their own layers if they will need further manual adjustment.

[Official documentation](https://docs.krita.org/en/user_manual/python_scripting/introduction_to_python_scripting.html)
