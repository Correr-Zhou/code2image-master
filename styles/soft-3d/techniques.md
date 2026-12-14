# Soft-lit 3D illustration rules

Choose the intended stylization, camera and material finish before small geometry. Author the scene in the requested program; inspect your generated result. The selected tool's reference supplies actual API details.

## SD1 — Use geometry, material and light together

**Use when** objects look generic, pasted together or identical apart from color. Model purposeful surface turns, attachment points and supports. Give important materials appropriate roughness, reflection and transmission; coordinate them through the scene's palette and illumination. Geometry should carry folds or assembly where needed, with quieter surrounding forms and selected fine modeling.

**Judge** overall volume and a representative material pair. If glass reads as an opaque shell, examine thickness, transmission and what can be seen through/reflected in it. If fabric looks rigid, improve its shape and normals before surface noise. Preserve the chosen degree of abstraction rather than making every object physically detailed.

## SD2 — Maintain contact and continuous softness

**Use when** soft shadows or mixed lighting are important. Establish grounded contact, then a continuous widening transition into the cast shadow. Choose a light/sampling approach appropriate to the scene scale; configure receiving/casting, bias, color space and tone mapping for the installed renderer. Several discrete lights can produce separated shadow outlines even when each shadow map is filtered.

**Judge** the real cast-shadow region and whole scene. If bands or repeated outlines appear, change the light distribution or integration instead of only blurring individual maps. If softness makes objects float, recover contact and local form. No fixed light count guarantees the desired result. Geometry or light edits may affect reflections/shadows beyond the edited object's bounds.

## SD3 — Tune the light in the gray-model study

Lock the camera and exposure. Compare two area-light sizes at the same position and similar subject brightness. Look along the shadow cast by a raised part, starting where its support meets the ground. Contact should stay tight while the far edge softens as the light grows. If a shadow hides a joint or a face, move the light sideways at the same distance and check where the shadow now falls. Restore the materials and place a bright strip against a dark surround where it reflects in a curved surface. Swap the two finishes on that same surface. The polished one should show a legible strip edge and the rougher one a wider, softer reflection.
