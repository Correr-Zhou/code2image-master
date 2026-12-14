# Draw in 2D with calculated light guides

Use this route by default when 2D artwork calls for calculated light. Render the useful information from a coarse shared scene, then draw the contours and material in SVG, raster paint or another native tool. In a study, transfer the main illuminated areas and shadows into the rough painted shapes. In the formal drawing, develop the contacts and silhouettes, then align the light to the developed surfaces.

## Compute the guide from the common scene

Use the intended scene and camera. Keep the shapes that locate supports, apertures and major cast shadows, with meaningful receiving planes. Render the visible surface or part IDs, the direct-light and cast-shadow masks, and any contact or contour guides needed by the drawing. Use the [calculated lighting workflow](calculated-lighting.md) to distinguish back-facing surfaces from surfaces blocked by something in the path of the light. Keep the geometry economical and record the camera and source direction with the resulting masks.

## Author the visible shapes in the drawing medium

Redraw the final silhouettes, overlaps, contacts and material shapes from the intended view. Preserve the relationships established by the study. Develop rough joins such as cloth over a limb or an object resting on a ledge with the [formal overlap rules](occlusion.md#develop-overlaps-from-study-to-formal-drawing). Give each important painted receiving region a corresponding named surface in the guide. The painter controls rounded contours, lost edges, restrained accents and how the medium represents the form.

## Transfer light by receiving surface

1. Align the guide and drawing to the same camera, canvas and coordinate system. For a stable surface, use its calculated light and shadow at those coordinates. For a redrawn surface, align corresponding edges or anchors and map that surface's guide into its drawn shape. A planar or piecewise map is enough if it preserves the shadow crossings and contact points.
2. Clip the mapped light to the **visible painted region of the receiver**. Keep the shadow on a near sleeve, table edge or stair face separate from the material behind it. When softening a light boundary, use samples inside that receiver. Preserve the common direction and where shadows turn across adjoining planes.
3. Where the guide is too coarse to describe small cloth folds, fingers or surface marks, complete them in the native drawing. Use local values, reflected color, edge clarity and material-specific strokes to keep the action visible. Where a redraw changes an important blocker, receiving plane or depth relation, update that portion of the source geometry and regenerate its guide.

## Inspect the painting and preserve the pipeline

Judge the clean drawing at its intended scale. Trace important shadows through contacts and corners, and check the developed silhouette beside the new light edge. A local crop or flat surface image can help identify a misregistered mask. Keep the guide-generation source and the receiver mapping or clipping in the rerunnable native source. Use the existing study and formal review renders to judge the picture.
