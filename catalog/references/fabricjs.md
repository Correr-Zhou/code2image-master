# Fabric.js

Use `Canvas` to manage the editor's objects when users need to select individual images or text with a marquee, drag them or scale them. For static compositing alone, you can use `StaticCanvas`. With Fabric 6 ES modules, you can import `Canvas`, `Rect` and `Textbox` and use `add` to add objects. After changing an object's geometric properties in code, call `setCoords()` to update its interaction coordinates, then call `requestRenderAll()`.

Save the result of `toJSON()` along with the asset locations and fonts. In Fabric 6, `loadFromJSON` returns a Promise. Wait for it to resolve before laying out or exporting the scene. Serialize application-specific IDs needed for further editing through custom properties. Keep event handlers and business logic in the application code. Use `toSVG()` for vector interchange and `toDataURL({format: 'png'})` for a pixel snapshot.

If objects disappear when you reopen the scene, first compare the object counts, types and IDs in the saved `objects` with those returned by `getObjects()` after reloading, and check the image load results. If export fails even with a transparent background, then check the cross-origin responses and loading parameters for remote images.
