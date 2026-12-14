# GIMP

First decide which adjustments to keep in layer masks. Attach each mask to its pixel layer. Record the layer's offset relative to the canvas and what black and white mean in the mask. Save an XCF to keep the edges editable. When a flattened deliverable is needed, export a separate PNG.

For automation, first check the installed major version, batch interpreter, and procedure database. GIMP 3 plug-ins can call the Gimp 3.0 interface through GI. Older Python-Fu scripts need to be ported to the actual API in use. Within the host, you can list layer names, bounds, and modes, and check whether each layer has a mask. If an offset appears on just one layer, check its local coordinates first.

[Official documentation](https://developer.gimp.org/api/3.0/libgimp/)
