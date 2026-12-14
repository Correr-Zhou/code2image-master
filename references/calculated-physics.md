# Calculate physical relationships

Use this workflow when an important silhouette, support, motion, reflection or liquid surface depends on a physical relationship. Establish the relationship while constructing the scene for the study. Use its calculated result to develop the actual shapes and material in formal drawing.

## Build the relationship into the shared scene

Identify the relationship the viewer should be able to see. Set its dimensions, material behavior, supports and contact points in the study scene with the camera and scale. Choose the smallest useful calculation and store its inputs with that scene. A static moment may need only a section, a balance calculation, a ray projection or a sampled curve. Use a simulation when several contacts or time-dependent effects materially change the pictured result.

Calculate the world-space positions, deformations or liquid shapes before projecting a study that depends on them. Recompute view-dependent results such as reflection or refraction for the views being compared. Reuse the same scene and selected projection for [occlusion](occlusion.md) and [calculated lighting](calculated-lighting.md). Include the visible evidence in the actual study, such as a contact edge, change in contour, or a reflection boundary that can be traced.

## Check rigid support and balance

Set the contact and support geometry and estimate the distribution of mass that matters to the picture. For a body at rest under gravity on a level base, compare the vertical projection of the combined center of mass with its support footprint. For a lever, register the loads and pivot and compare their moments. For leaning or hanging forms, include contact or suspension forces and the geometry of their supports. Keep the support that bears the load in the visible construction, such as a foot, pivot, rim or ground contact. Use the [IK construction](inverse-kinematics.md) to connect a human pose to those supports when relevant.

## Calculate flexible shape and contact

Set the unloaded shape, held points, external loads and surfaces that touch the material. Choose constraints that match its behavior. A rope can use length and tension along a line. A fabric sheet can retain its panel dimensions while bending and folding. A thick pad may lose volume under compression or move filling toward the sides. Derive the scale and direction of the important deformation and the contact region. Draw secondary folds, seams and material accents around that construction.

## Calculate reflection, refraction and scattering

Set the relevant optical interfaces in the shared scene. Use the camera and surface normals to place mirror images or reflected features. Use refractive indices and interface normals to find transmitted paths where shifted shapes, a prism or a caustic matter. Where fog, smoke or translucent material is consequential, use path length and suitable attenuation or spread to place the visible effect. Clip or composite each result within the actual glass, mirror, water or atmospheric region. Use the intended roughness and medium to set edge clarity.

## Calculate liquid flow and free surfaces

Start from the source, gravity, container or channel, and the receiving surface. A liquid at rest takes a level free surface through its container. A moving stream can use an outlet direction and speed to find its path and impact point. Use changes in stream width, deflection, waves and splashes where they help explain what the flow is doing. Connect those marks to the same impact points and boundaries, and clip them to the visible liquid and receiving surfaces.

## Carry the construction into formal drawing

Use the consequential positions, contours, visible regions or paths in the painting source. Develop the material, edges, local marks and light from those relationships. Keep continuity through contact, occlusion and surface changes. When a redraw moves a support, changes a shape or interface, or shifts the camera, update the affected part of the model and regenerate its guides. Inspect the clean painting and trace the relationship from cause to visible effect. Keep the relevant parameters and rerun source with the artwork.
