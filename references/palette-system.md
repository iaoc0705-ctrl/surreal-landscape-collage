# Palette system

Use this reference whenever color starts repeating across a series. The palette is a compositional decision, not a final filter.

## Palette families

Choose one family and assign the roles explicitly:

| Family | Dominant field (55–70%) | Supporting mass (20–35%) | Accent (5–10%) | Best use |
|---|---|---|---|---|
| Ochre / ultramarine / sage | sun-baked ochre or parchment gold | deep ultramarine land or sky | dusty sage or pale mint | desert road, stone, dry grass |
| Tangerine / violet / petrol | tangerine or apricot sky | dark petrol water/architecture | electric violet disk or seam | dusk coast, harbor, city edge |
| Chartreuse / plum / peach | acid chartreuse vegetation or haze | plum-purple mountain/void | soft peach sun or cut edge | cactus basin, surreal garden, portrait anchor |
| Indigo / lemon / mineral gray | indigo night or blue-black sky | mineral gray rock/building | lemon-yellow disk, road, or flock | moonlit mountain, brutalist architecture |
| Terracotta / mint / lilac | terracotta earth or wall | pale mint water/sky | lilac cloud, crescent, or shadow | warm interior, canyon, low horizon |
| Amber / olive / ink | amber haze or dry field | olive vegetation/sea | near-black ink silhouette | quiet harbor, rider, sparse graphic scene |
| Rose / pistachio / cobalt | dusty rose sky or ground | pistachio land/sea | small cobalt cutout or reflection | high-key editorial, open negative space |
| Near-monochrome + one alien accent | one controlled family such as smoke-gray, rust, or lavender | a darker/lighter value of the same family | one unexpected hue only | premium poster-like social thumbnail |

These are starting points, not mandatory swatches. Keep the relationship and value hierarchy even if the exact hue shifts with the supplied image.

## Rotation rules

- In a multi-image set, do not reuse the same dominant/supporting pair in adjacent images.
- Rotate the harmony type as well as the hue names. A four-image set should not be four equally saturated complementary duotones. Mix at least three approaches: complementary, analogous with one alien accent, warm-neutral field with a cool accent, and near-monochrome with one high-chroma interruption.
- If one image uses red/blue or teal/coral, the next image must use a non-blue dominant or a non-red accent; preferably switch to ochre/ultramarine, terracotta/mint/lilac, indigo/lemon/mineral gray, or amber/olive/ink.
- Do not distribute all hues evenly. One broad field, one secondary mass, and one small surprise read more intentionally than a rainbow of equally bright objects.
- Keep the impossible object as the accent when possible: lemon disk in an indigo scene, violet seam in a tangerine scene, mint ocean slice in a terracotta scene. The accent should explain what is impossible, not decorate every surface.
- For image-to-image, retain the source's readable material values first, then shift hue by region. Do not flatten skin, foliage, masonry, or water into the same hue.

## Prompt line

Write a line in this form rather than a generic color list:

`Palette: [family]; dominant [hue] covers [field]; supporting [hue] holds [land/water/architecture]; accent [hue] appears only on [impossible motif]. Do not introduce the default red/blue or teal/coral duotone.`

## QA

Reject or revise a result when:

- the image can be described as “blue background with red object” despite a different requested family;
- the hues changed but every image still uses the same 50/50 complementary-poster formula;
- the sky, land, water, and inserted object all share one undifferentiated hue;
- the accent occupies more than roughly a tenth of the frame and competes with the main silhouette;
- the new image is visually interchangeable with the preceding image in a comparison carousel.
