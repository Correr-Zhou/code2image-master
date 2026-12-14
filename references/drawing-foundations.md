# Foundations for expressive coded scenes

Read the parts needed for the brief. Believable structure is the default; these methods apply across styles and languages without requiring photorealism. A watercolor, graphic figure or stylized animal can retain credible relative sizes, connected anatomy and support. Honor requested exaggeration, abstraction or surreal scale; keep other relationships internally coherent. Sketch difficult relationships cheaply before detail and judge the rendered result.

## Relative scale and proportion

Choose a few anchors appropriate to the scene: a figure's body/hand, a familiar object or a structural opening. Relate interacting objects to those anchors before filling them in. Furniture, handles, tools and spaces should fit their intended users unless a deliberate scale contrast is part of the brief. Distinguish world size from apparent size: perspective and foreshortening can change projected proportions. Do not enlarge isolated parts merely to make them easier to draw; change viewpoint or overall focal scale instead.

For a body, place head, torso/pelvis and major joint anchors before contours. Check limb length relationships, joint continuity, plausible bending and the count/placement of visible parts, accounting for foreshortening and occlusion. Use proportions appropriate to the depicted person, animal or stated stylization rather than imposing a single adult body template. Simplified hands or faces are acceptable at small scale; accidental disconnected limbs or implausible grasp are not an artistic requirement.

### Human figure proportions

Use age-appropriate human proportions by default. Follow the figure design required by the brief, including deliberate proportions for a chibi character, a specific person or an exaggerated style. Keep that character's own proportions coherent across poses and views.

Establish each figure's lengths in a neutral pose and a consistent scale before bending or projecting it. For a naturalistic adult without a reference, about 7–8 crown-to-chin head heights for standing height is a drawing guide. The crotch is near mid-height. The knee is near the middle of the distance from the hip joint to the floor. The hip-to-knee and knee-to-ankle segments are comparable, with the thigh often a little longer. With arms hanging, the elbow is near the lower ribs or waist, the wrist near the crotch level, and the fingertips around mid-thigh. The shoulder-to-elbow and elbow-to-wrist segments are comparable, with the upper arm typically a little longer. Use matching lengths for corresponding left and right segments unless the depicted person or design calls for asymmetry. These landmarks are starting points for drawing ([Richer's figure proportions](https://www.proko.com/course-lesson/human-proportions-average-figure)).

Judge proportions again on the actual study or artwork at normal viewing size. Trace the hip, knee and ankle, and the shoulder, elbow and wrist through clothing and overlap. Make the bend readable in the silhouette or plane change. Check when an apparently long segment comes from strong foreshortening of its neighbor, an unreadable joint or a contour that starts at the wrong landmark. If the figure still reads as distorted, adjust the stance, bend direction, view or contour while keeping coherent lengths and contacts. For a hard pose, use a joint overlay or another view to identify the cause, then inspect the clean rerender.

## Action and contact

Start from action: what bears weight, what is touched, where attention points. Place support/contact anchors before filling the silhouette. For an arm choose shoulder → elbow → wrist → target; for a standing/climbing figure choose hip → knee → ankle → supporting surface. Keep the joint chain inside plausible limb lengths. Hands overlap the gripped object; fingers wrap its near edge.

Use a local transform for each limb/object instead of scattered global coordinates. A two-segment arm can be placed from endpoints and elbow side: for lengths a,b and target distance d, shoulder angle is atan2(dy,dx) ± acos((a²+d²-b²)/(2ad)). Keep valid reach |a-b| < d < a+b. This is a placement aid, not an anatomy renderer. Show the chain in the structural preview; judge the final silhouette.

Exaggerate gesture deliberately when stylizing; preserve contact and direct face/eye axis toward the activity. Check that body mass is supported by the feet, seat or other contact, and that objects have credible supports. Inspect shoulder/elbow/wrist and hip/knee/ankle chains as connected actions rather than separate decorative shapes. Negative spaces between arm/body and legs often communicate action better than extra facial marks. Fix failed reach, balance or scale in the sketch; texture cannot conceal them reliably.

## Space and occlusion

Choose one coherent perspective convention. For sections, define shared front/back floor corners; derive slabs, furniture and circulation from them. In free scenes establish horizon and main plane directions. Repeated elements shrink into depth. Use [occlusion and compositing order](occlusion.md) to place foreground cut faces, occupants and furniture at their local overlaps. Test an overlap before multiplying shelf/stair motifs.

In the study, include a representative occupant, usable furnishing and relevant connection between spaces when their fit matters. Check access, headroom, supports and front/back ordering against the same scale anchors. Simplify the marks rather than omitting the evidence needed to judge these relationships. For machinery, show how the main moving part, mount and operator meet before adding small fittings. Keep these judgments consistent with the chosen stylization.

A selective contact shadow grounds an object. Use the contact and visibility boundaries to decide where the shadow belongs.

## Principal forms in a rough and a painting

A rough needs enough actual form to judge its key relationship; formal painting develops its expression and material structure. For construction of expressive bodies, growing forms, objects, occupied space and type, use the relevant section of [positive form language](form-language.md). The scale, reach and space anchors above support those choices; they are not a complete shape vocabulary or a prescription for realism.

A new view changes the visible planes, foreshortening and occlusion. An affine transformation of an old illustration alone does not establish that camera. Keep coherent construction while redesigning its expressive contours and overlaps.

## Values and light

Choose three or four large value groups and a focal contrast relationship. Before texture, view a thumbnail/grayscale copy: can the action and dominant mass still be read? Keep peripheral detail inside its larger value group. Give the brightest patch and strongest edge a reason.

For mixed lighting decide which planes face each source, which are occluded and what is reflected. Paint light into local planes rather than broad warm circles over the complete image. Preserve material colors; warmth alone cannot differentiate metal from fabric. Reflected light stays restrained relative to direct light. Simplify these relationships to fit the chosen expression.

For a consequential beam or shadow that crosses several forms, use [calculated lighting](calculated-lighting.md) to derive its boundaries from their shared geometry.

## Form, edges and marks

Contours and interior color/line relationships have different jobs. Use [form/medium guidance](art-direction.md#make-the-medium-shape-the-subject) for the chosen vocabulary and [surface phenomena](surface-phenomena.md) for turning, folds, glass or other material mechanisms. A flat design may establish the form through planes and gaps; it need not acquire gradients.

Choose lost, soft and firm edges locally. Focal contact/expression deserves controlled edges; distant atmospheric contours may merge. Blanket blur destroys hierarchy, equal outlines flatten space.

Use coarse marks for large planes and fine ones for necessary contacts; vary marks by material and curvature. Pigment noise belongs inside a form, not in place of form. Consult the selected medium for concrete options.

## Composition, richness and revision

Use [art direction](art-direction.md#give-the-main-form-expressive-character) to turn credible anatomy, growth and construction into expressive principal forms. Judge gesture, contour rhythm, mass sizes and gaps in the intended encounter; correctness alone does not establish character. The same guidance connects form behavior to painterly, graphic, line, print and discrete treatments without prescribing a subject or viewpoint.

Use [visual rules](visual-rules.md) for detail hierarchy/integration and the [workflow](workflow.md#3-design-and-iterate-a-lightweight-study) for candidate, image-informed revision, budget and synchronization requirements. When groups move, recompute their scale, perspective, support, contacts and occlusion together; keep that knowledge aligned with the selected design.

When correcting reach, scale or support, retain effective gesture, overlap and focal silhouettes, then recheck their expressive effect in the whole image. A believable pose may be dynamic, curved or asymmetrical. These anchors establish relationships; formal painting can replace the study's exact contours and methods. Clear contact and perspective support the story; finish also depends on the intended medium, material differences and meaningful detail hierarchy.
