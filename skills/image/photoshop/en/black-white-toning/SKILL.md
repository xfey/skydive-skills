---
name: photoshop-black-white-toning
title: "Black & White channel mixing and Gradient Map toning"
description: "Control grayscale brightness by source hue, then map luminance to separate shadow and highlight colors."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Black & White, monochrome, Gradient Map, fine art]
sources:
  - title: "Convert color images to black and white in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-effects-techniques/convert-a-color-image-to-black-and-white.html"
  - title: "Adjust color and tone with Curves adjustment  | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-corrections/adjust-color-and-tone-with-curves.html"
  - title: "Hidden Photographic toning presets in Photoshop, Color grade Photoshop with Gradient Maps - PhotoshopCAFE"
    url: "https://photoshopcafe.com/hidden-photographic-toning-presets-photoshop-color-grade-photoshop-gradient-maps/"
---

# Black & White channel mixing and Gradient Map toning

**Black & White** uses the original hues to separate areas with similar brightness. Keep the source in RGB so the six color sliders remain effective.

1. Choose `Layer > New Adjustment Layer > Black & White`. In **Properties** use the on-image adjustment tool. Drag left to darken the sampled hue or right to lighten it.
2. For strong warm–cool separation try **Blues 5**, **Cyans 30**, **Yellows 75**, **Reds 55**. Reduce differences between neighboring sliders if gradients show banding.
3. Add **Curves** above the conversion for overall contrast. Try input/output points **60 → 52** and **190 → 200**, keeping the black and white endpoints fixed.

![Channel mix · Original hues, Mixed grays, Toned print](./assets/diagram.svg)

4. Add `Layer > New Adjustment Layer > Gradient Map`. Click the gradient and set the lower stops to **#162539** at **0%** and **#FFE9C9** at **100%**.
5. Use **Color** at **20–35% Opacity** for a cool print with warm highlights. Hide this layer for neutral monochrome.

![Layers · Gradient Map, Curves, Black & White](./assets/settings.svg)

![Black & White illustrated before and after](./assets/before-after.png)
