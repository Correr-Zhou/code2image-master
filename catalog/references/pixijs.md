# PixiJS

When many objects share an atlas and need to move, scale or switch images frame by frame, each `Sprite` can reference a different frame from the same texture source. In v8, after creating an `Application`, first call `await app.init(...)`, then mount `app.canvas`. Use `Assets.load` to wait for the assets, add the sprites to a `Container` in back-to-front order, and set `anchor`, `position` and `scale`.

To output a still frame, lock the animation time after updating the state. Select `app.stage` or an individual container and pass it to `app.renderer.extract.canvas(...)` to extract the pixels. Deliver the scene script, atlas description and source textures together so the recipient can change anchors or replace frames. A PNG alone records only the pixels in that frame.

If a sprite is offset or the extracted bounds look wrong, print the texture’s `frame`, `orig` and `trim` and the sprite’s local bounds. Check which transparent margins the packer trimmed and how the anchor is defined. Also record the rendering resolution and target container to avoid inferring export dimensions in pixels from the CSS display size.
