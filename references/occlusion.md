# Occlusion and compositing order

Use this when overlap establishes depth, an action, a support or an intentional graphic weave. Decide what is visible from the intended view before refining individual parts. Compositing order is the order in which painted parts cover each other. Author the parts in any convenient order, then assemble them to give the intended visibility.

## Determine what covers what

1. **Use the picture's viewpoint and spatial construction.** Start with the camera or drawn viewpoint, the relevant surfaces and the points where parts meet. Mark which shoulder is farther away, where a palm reaches an object and which face of that object passes in front of it. Perspective guides, a shared ground plane or existing IK geometry can supply that evidence. For deliberately flat design, use the intended front-to-back reading of the shapes.
2. **Compare overlap regions.** Compare the surfaces at the same projected location. Identify the contour that continues through the junction and the edge that ends against it. Follow a bent limb or an object with thickness through each junction. Different parts of the same object can have different depth relationships. Separated shapes can keep any convenient order.
3. **Check the contact as a separate relationship.** Establish where a hand grips, a foot lands or a surface bears weight. Consider what should still be visible on either side of the contact. A hand may reach the correct target and still look pasted on when the wrong fingers or the wrong edge remain visible. Keep nearby edges deliberately separated where a gap matters.

Record the consequential overlaps in the existing plan or drawing source as needed. A short local statement is enough, such as “the body hides the far sleeve root, and part of the far hand wraps over the turned edge of the object.” Use each new candidate's actual viewpoint for these decisions.

## Apply the order to the artwork

**Sort by part when the ordering agrees.** If one part consistently covers another wherever they overlap, composite the farther part first. A far sleeve can be painted behind the torso and the near sleeve over it. The part of the far sleeve outside the torso silhouette still shows. With several parts, build the order from these pairwise relationships and reuse it in the render.

**Split or mask when the order changes.** A single order can fail when forms wrap, cross more than once, or create a loop of contradictory pairwise relations. Split only the region that needs a different order or create local visible regions. In a grip, place the bits of palm or fingers that pass behind the object under its edge and place the fingers wrapping onto the near face over it. In a seated pose, the seat edge may cover part of the far thigh before the near thigh interrupts the edge. In graphic lettering, the same technique makes a contour weave in and out of letters.

**Use the contours that actually render.** Derive a mask from the relevant silhouettes or shared boundary. Where a nearer opaque surface covers part of a shape, remove that covered area from the farther shape's visible region. A mask for the object's own outline confines its paint, but visibility also depends on any person or object in front of it. Work with native groups and `clipPath` or masks in SVG, alpha masks in raster paint, or transparent outputs from the actual drawing tools. In mixed-backend work, agree on canvas size, origin, projection, and alpha; align all masks and paint to those coordinates. Keep visibility separate from material opacity. A solid body can hide what sits behind it while retaining textured or translucent-looking strokes on its surface. For glass or haze, decide what shows through and composite that effect with its intended opacity.

Use the same camera-visible regions for [calculated lighting](calculated-lighting.md#resolve-camera-visibility-before-compositing-light). Where an apron covers a thigh, its own paint and illumination cover the hidden trouser area. The thigh's shading begins at the visible hem. Preserve this edge when softening light on either surface. Parts hidden from the camera can still block the light.

### Develop overlaps from study to formal drawing

A study can use simple volume, silhouette and layer order to establish an action. When developing a formal picture from it, revisit the consequential joins and overlaps using the actual forms in the chosen view. Carry the established action and composition forward. Redraw provisional ends, cut edges and seams so the finished contours and material show how forms actually meet or pass behind each other.

- **Where parts belong to a continuous form, follow the volume through the join.** A limb should turn out of the shoulder or hip. Keep the useful contour, plane or fold continuous where it crosses a construction boundary. For an apron over a bent leg, draw the fabric lying over the hip and let the trouser leg emerge under the visible hem. Hide the provisional end of the underlying thigh where the apron covers it.
- **Where different forms touch, make that contact legible.** Show the relevant edge, grip, deformed surface or narrow contact shadow within the intended medium. A hand around a handle needs the contour changes that show both the part held behind it and the fingers on the near side. A box sitting on a shelf needs a clear support edge or contact cue.
- **Where forms only overlap in projection, preserve their separation.** Let the visible foreground edge interrupt the farther edge. Keep enough of the farther form visible to identify its continuation or air gap. Use plane, value or edge cues where two unrelated silhouettes would otherwise merge.

Use the existing formal construction or review render to catch an exposed end of a limb, an unrelated seam across a surface or a pasted-on shape. Inspect the silhouette or flat local colors if the cause is unclear. Adjust the relevant shapes and visibility together, then apply light, shadows and material to the revised visible regions. Confirm the relation in the clean formal image.

### Use depth masks when the geometry supports them

Use a per-pixel depth pass when several surfaces interleave or changing views and poses make hand-authored masks costly, and a sufficiently accurate scene already exists or is worth modeling. A renderer's depth buffer or a CPU depth rasterizer can render distinct opaque part IDs from the same camera and compare surface depth at overlapping pixels. Emit visible regions or masks and use them to composite the actual drawing. For transparent surfaces, use their depth to place and clip their effects over the visible opaque base. A cyclist behind glass remains visible through the pane and disappears behind the solid mullion. A low-detail or solid-color render can expose a wrong order without adding an extra artistic stage.

IK supplies joint positions and lengths. Add the appropriate volumes and thickness for sleeves, torso, foreground solids and contacting hands where they compete for the same pixels. Check small junctions against the painted silhouettes, especially fingers and cuffs, and use a more accurate local shape or a hand-authored correction when the coarse geometry clips them too far. Use ordinary layer order or local masks when the visible relationships are straightforward.

## Check the overlap in the picture

Inspect the composited study or artwork at its normal viewing size. At an important opaque junction, trace the near edge and the interrupted far edge. Through a transparent surface, trace the visible far contours and the surface effect over them. Look for a far limb painted across the chest, double edges, a floating hand, a cuff that covers the grip, or marks that cross the foreground boundary. A crop, flat-color construction or part-ID image can help diagnose the source. Reopen the final image after the correction and check that the intended gesture, contact and medium remain legible.

Recompute affected ordering and masks after changes to the viewpoint, scene geometry, pose, or a paint edge that defines the overlap. Use the existing study and formal review points. A direct drawing with obvious layering can use the same checks on its first render.
