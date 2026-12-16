---
name: photoshop-product-color-replacement
title: "Hue/Saturation ranges, masks and neutral color replacement"
description: "Isolate a hue interval, feather its boundaries and choose a fill mode for low-saturation materials."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Hue/Saturation, recolor, Solid Color, product photography]
sources:
  - title: "Replace object colors with Hue or Saturation in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/selective-color-adjustments/replace-object-colors-by-applying-a-hue-or-saturation-adjustment.html"
  - title: "Adjust hue and saturation in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-corrections/apply-a-hue-or-saturation-adjustment.html"
  - title: "How to Change the Color of Anything in Photoshop, Even Difficult Images - PhotoshopCAFE"
    url: "https://photoshopcafe.com/change-color-any-object-photoshop/"
---

# Hue/Saturation ranges, masks and neutral color replacement

The layer mask controls location. The hue interval controls which colors change within that mask. Neutral pixels have little hue information to shift.

1. For a spatial limit make a selection with **Object Selection (W)** before choosing `Layer > New Adjustment Layer > Hue/Saturation`. The selection becomes the mask.
2. In **Properties** target a color range. Temporarily exaggerate **Hue** to see the affected pixels. The inner handles define full strength, the outer handles set the falloff.

![Color isolation · Original hue, Layer mask, Shifted hue](./assets/diagram.svg)

3. Adjust **Hue** and **Saturation** with **Lightness 0** to start. Use **Color** blend mode to preserve luminance. **Colorize** assigns a common hue, including to gray midtones.
4. For white areas use `Layer > New Fill Layer > Solid Color` with the same selection. **Multiply** darkens white toward the fill color and preserves shading. Mask out specular highlights.

![Color replacement · Saturated pixels, White areas, Protected areas](./assets/settings.svg)

![Dye color illustrated before and after](./assets/before-after.png)
