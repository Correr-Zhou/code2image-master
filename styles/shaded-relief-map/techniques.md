# Techniques for drawing a shaded relief map

## Start with a surface that can drain

Sample a DEM or, for fictional terrain, generate an elevation field from ridge and valley lines. Make each river reach descend downstream. At a confluence, check the elevations of both tributaries and the main riverbed. To generalize the terrain, first smooth the elevations, then derive slopes, contours, and drainage from that same surface. This keeps the river lines from staying in their original positions when the shaded landforms shift.

## Derive light and shade from surface normals

Use the actual grid spacing to estimate the east–west and north–south elevation derivatives and construct an upward-pointing unit normal. For the chosen light direction, take the dot product of the normal with the unit vector pointing toward the light. Retain an ambient light level. Convert between the north direction in projected coordinates and screen coordinates, where the y axis points down. Lighting from the northwest often helps viewers distinguish convex and concave forms. Fill light from several directions can open up dark valleys, but the main direction of light and shade must remain clear. As needed, overlay hypsometric tints within a narrow range of lightness.

## Correct a river that appears to ride a ridge

Read a profile from a known summit to the valley floor. Confirm on the map that the light and dark sides change with slope aspect. The river line lies on the valley floor, and in an ordinary river valley the contours that cross it form a V pointing upstream. If the relief reads in reverse across the whole area, check the y axis and light direction. If one river crosses a ridge, correct the alignment of the drainage network with the elevation data. The valley mouth should still be visible after local adjustments to label placement.
