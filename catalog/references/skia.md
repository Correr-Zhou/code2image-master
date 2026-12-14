# Skia

If you have a C++ layout or compositing engine and need consistent stroking and clipping, you can design the drawing entry point to accept a `SkCanvas*`. Use `SkSurface` for pixel storage and pass `SkPath` and `SkPaint` to the canvas returned by `getCanvas()`. Before calling `drawPath`, choose fill or stroke and set the line width and antialiasing. Use `save()`, `clipRect()` and `restore()` to limit the scope of local coordinate changes and clipping.

`makeImageSnapshot()` returns a snapshot of the current surface as an instance of `SkImage`. Writing a PNG also requires an encoder compatible with the current build. If you need to replay commands later, you can draw on the canvas returned by `SkPictureRecorder::beginRecording` and finish with `finishRecordingAsPicture()`. Keep the geometry model and host code as the editable originals, and retain the original dimensions and color space of the asset files.

After a matrix transformation, local coordinates can fall entirely outside the clip. When debugging, print the surface width and height, the current transform and the result of `getDeviceClipBounds()`, then check the path bounds. You must convert device and local coordinates to the same space before comparing them.
