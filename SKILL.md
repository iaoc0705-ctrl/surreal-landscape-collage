---
name: surreal-landscape-collage
description: "Create original high-saturation surreal landscape photo collages from text prompts or reference images, using palette-rotated retro color, oversized celestial forms, bird motifs, coast/mountain/desert anchors, and dramatic scale shifts with crisp or softly blended composite layers. Use for vivid dreamlike landscape collage artwork; do not use for ordinary photo filters, generic photorealistic landscapes, or copying a living artist's exact work."
---

# Surreal Landscape Collage

Use this skill when the user wants an original image with the visual logic of vivid surreal landscape photo collage: a believable landscape interrupted by a restrained set of impossible celestial or biological motifs. The source series has both land-and-sky scenes and sky-heavy coastal/harbor scenes, so do not force every output into a desert or cactus setting.

## Operating modes and series control

Route the request before writing the prompt:

- **Text-to-image:** no user image is supplied. Invent an original landscape anchor and one clear impossible relationship from the composition archetypes below.
- **Image-to-image style transfer:** a user image is supplied. Treat it as the **content/composition source**, not as a work to copy. Preserve the recognizable subject, pose or landmark, primary perspective, and broad light direction; transform the scene into this skill's surreal collage language. Do not add unrelated objects just to make it look more fantastical.

Image-to-image is not a color filter. Unless the user asks for a restrained treatment, use **conceptual recomposition**: keep the source anchor recognizable, but introduce one visual metaphor and at least two spatial interventions (for example, a cutaway opening, impossible scale, an inverted reflection, a suspended fragment, or a hard split between two worlds). A successful result should be describable as an idea, not only as a palette.

When the user wants a result for social sharing, portfolio presentation, or a before/after comparison, use **shareable impact mode**: design for a one-second read at phone-screen size. Choose one iconic impossible event, make it large enough to dominate the thumbnail, use a restrained two- or three-color graphic system, and leave a clean silhouette or negative-space field around it. Prefer a bold visual thesis such as “a person standing inside a lifted ocean slice,” “a shadow becoming a second landscape,” or “a landscape folded into a hard geometric plane.” Do not pile on moons, birds, clouds, and decorative effects; memorability comes from one strong gesture, not object count.

For a series or comparison set, use **palette-rotation mode**: every image gets a different dominant hue family, accent pair, and color-harmony strategy. Never let the default become red/blue, teal/coral, cyan/magenta, or four consecutive complementary duotones across the whole set. Choose the palette before writing the scene prompt, and keep the same palette roles throughout the image: dominant 55–70%, supporting 20–35%, accent 5–10%. Read [references/palette-system.md](references/palette-system.md) for usable families and rotation rules.

For image-to-image requests, explicitly separate the invariants from the changes:

- Keep: subject identity or main object, readable silhouette, camera viewpoint, major horizon/geometry, and the user's intended crop unless they ask to change them.
- Transform: color field, sky/atmosphere, scale relationship, one graphic intrusion, and at least one structural or depth intervention; edge treatment and restrained analog surface texture are finishing layers only.
- Avoid: face drift, extra limbs, melted architecture, unreadable subject boundaries, generic beauty retouching, or a fully replaced background when the user asked for a style conversion.
- Avoid: simple recoloring, a stock sunset, a pasted moon plus birds, generic fantasy wallpaper, or any result whose only change is grading.

If the source is not a landscape, map its strongest structural feature into a landscape-collage role: a person can become the rider/void anchor, a building can become the monument, and an ordinary street can become the low-horizon or split-sky base. Keep the result original and do not reproduce a named living artist's exact image.

## Creative target

- Start from one recognizable photographic landscape anchor: desert highway, cactus basin, alpine lake, mountain valley, beach, harbor, city coast, rural road, or a rider on a beach. Some images are intentionally sky-dominant with only a thin horizon or harbor structure.
- Add 1–3 intrusion types rather than many nested worlds: an oversized sun or moon, a crescent, a repeated flock of birds, a cactus in impossible scale, a rider silhouette, or a strange atmospheric band. A bird flock may contain many repeated silhouettes; it is one motif, not many competing subjects. Do not assume that the disk is red or that the water is cyan; assign each inserted motif a color role from the selected palette family.
- Make one clear scale or context shift: a perfectly flat lemon or peach sun behind a cactus, birds crossing a moon larger than the mountain, a road leading toward an impossible sky, or a tiny moon over a city harbor.
- Keep the landscape readable. The collage is strongest when the base photo feels plausible and the inserted elements feel deliberately cut out, slightly misregistered, color-blocked, or lightly haloed. The insertion can be flat graphic (red disk, yellow disk, crescent) or photographic (textured moon, natural-looking bird or horse silhouette) as long as the scale/context shift is unmistakable.

## Composition-first routing

Choose one composition archetype before choosing objects. Do not default to “landscape plus giant moon.” Read [references/composition-archetypes.md](references/composition-archetypes.md) when the user wants a close match to the source series.

- **Small celestial anchor / vast sky:** tiny or medium sun/moon, 55–75% open sky, low horizon, sparse foreground. The celestial mark should feel isolated rather than like a poster centerpiece.
- **Bird-field / offset disk:** a large flock of individually readable birds fills the sky as a rhythm; a lemon, violet, peach, or other palette accent disk sits off-center and is partly secondary. Use a low mountain or road band below.
- **Rider against the luminous void:** one dark rider/horse or human silhouette dominates the lower third against sea, sunlit cloud, or a glowing horizon. Keep the silhouette legible and avoid adding a second celestial focal point.
- **Split-sky mountain panorama:** a sharp mountain or river panorama below a deliberately divided sky using the selected palette family (for example ochre/ultramarine, terracotta/mint, or indigo/lemon), with only a small crescent or distant bird trace.
- **Monument and disk:** one monumental mesa, butte, cactus, or rock tower is the compositional anchor; a flat lemon, peach, lilac, or mint accent disk is oversized behind it; use only a few birds and substantial negative space.
- **Quiet harbor / low horizon:** boats, bridge, masts, or a city edge occupy the lower quarter; most of the frame is an underexposed amber/olive, tangerine/petrol, indigo/lemon, or other selected palette field with a tiny moon and very distant bird line. Preserve the quiet mood.

The archetype controls scale and density: state the horizon height, sky share, celestial size, bird count/role, and foreground silhouette before describing the color grade. If a generated result reads as a generic fantasy wallpaper, the archetype was under-specified; revise composition and object scale before adding more style adjectives.

Dreamlike does not mean merely cinematic or beautiful. For the rider and harbor archetypes, require at least one non-natural decision: a flat color field, an impossible cloud-to-figure proportion, a deliberately tiny celestial mark, an unnaturally empty sky, or a collage-like edge relationship. If the result could be used as a travel photograph, it has failed the style check even when the color grade is correct.

## Surface and color language

- Use saturated retro color grading, but rotate the palette deliberately. Select one palette family before prompting and name its dominant, supporting, and accent colors. Valid families include ochre/ultramarine/sage, tangerine/violet/petrol, chartreuse/plum/peach, indigo/lemon/mineral gray, terracotta/mint/lilac, amber/olive/ink, or a near-monochrome family with one unexpected accent. Teal/coral and red/blue are allowed only when the user requests them or when they are explicitly chosen as one family—not as the unspoken default.
- Maintain material separation: use the dominant hue for the broad sky or ground field, the supporting hue for the secondary land/architecture/water mass, and the accent hue sparingly on the impossible intrusion. Do not make every object equally saturated or alternate red and blue object-by-object.
- Preserve high-definition photographic texture: tack-sharp rocks, vegetation, water, clouds, and architecture with strong local contrast and readable fine detail. The dreamlike quality should come from impossible scale, color, and context, not from blur.
- Keep surface aging restrained: fine low-amplitude grain, sparse dust, and barely visible edge halation or color bleed. Do not soften the whole image, smear details, add foggy diffusion, or apply heavy print damage.
- Favor crisp graphic shapes for inserted elements: clean circular suns/moons, silhouette birds, flat color bands, and precise cutout edges. Photographic moons and natural-looking light are valid, but their texture and boundaries should remain clear. Paper fibers are optional; they should never overpower the photographic base.
- Use dramatic dusk, night, or surreal color light. Avoid neutral documentary grading, pastel minimalism, glossy 3D rendering, sterile vector-flat output, and accidental red/blue duotone when no palette was requested.

## Composition rules

- Prefer vertical 4:5 compositions for landscape portraits, with occasional wide 3:2 or square framing when the scene calls for a road, harbor, or broad sky.
- Use strong horizontal bands when a foreground exists: sky, cloud belt, mountain/architecture band, then foreground road, water, scrub, or boats. Sky-only or harbor compositions may omit the middle bands. Let one circular/crescent celestial form or bird group establish the focal point.
- Use asymmetry, cropped foreground objects, and large areas of sky. A centered sun/moon is acceptable when it acts as a graphic anchor; avoid adding multiple competing focal symbols.
- No text, watermark, frame, or recognizable brand marks unless explicitly requested.

## Prompting workflow

1. Select a composition archetype, then identify the landscape anchor, horizon height, sky share, graphic intrusion, scale/context shift, **palette family and color roles**, aspect ratio, and whether any supplied image is only a style reference or an edit target. In a batch, record the previously used dominant/supporting pair and choose a visibly different pair.
2. Write one production-ready text-to-image prompt using the structure in `references/prompt-template.md`. Describe the compositional hierarchy and negative space before listing inserted graphic elements.
3. Generate with the image API using `gpt-image-2.5-sunburst` by default. For text-to-image, send only the production prompt. For image-to-image, send the user's image as the input image and include the keep/transform/avoid invariants; do not upload an image when the user explicitly requests text-only generation.
4. Inspect for a readable base landscape or preserved source subject, a clear visual idea, at least two structural interventions, a distinct palette family with a clear dominant/supporting/accent hierarchy, saturated retro color, high-frequency photographic detail, crisp subject edges, restrained grain, and clean separation between photographic and graphic elements. If the result is merely recolored, or if it collapses into the same red/blue look as the previous image, rewrite the prompt around a stronger metaphor and a new palette family before changing surface effects. If identity or geometry drifted, strengthen the keep list while preserving the conceptual intervention. Iterate one targeted change at a time.

## Important boundary

The goal is an original visual vocabulary inspired by surreal collage principles. Do not reproduce a specific artist's signature composition, exact image, or portfolio piece. If the user names a living artist, translate the request into neutral attributes such as “high-saturation retro landscape photo collage, oversized celestial circle, bird silhouettes, analog grain, hard-edged cutout composite.”

For reusable prompt scaffolding, read [references/prompt-template.md](references/prompt-template.md).
