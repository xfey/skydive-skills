---
name: premiere-pro-hsl-skin-tone
title: "Lumetri HSL Secondary: Key Ranges, Matte Refinement and Correction"
description: "Use HSL range handles, matte previews and the YUV vectorscope to isolate and correct a color."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["skin tone", "HSL Secondary", "vectorscope", "Lumetri", "mask"]
sources:
  - title: "Correct color using HSL Secondary Controls in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/correct-color-using-hsl-secondary-controls.html"
  - title: "Understand Lumetri Scopes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
  - title: "Create and edit multiple Lumetri Color effects in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "Pro Tips for Stunning Color Grading — Premiere Gal"
    url: "https://premieregal.com/blog/2024/5/21/pro-tips-for-stunning-color-grading"
---

# Lumetri HSL Secondary: Key Ranges, Matte Refinement and Correction

Hue, saturation and luma jointly define the key. The vectorscope shows hue by angle and saturation by distance from center.

1. In **Window > Lumetri Color > HSL Secondary > Key** sample with **Set color**. Use the + and − eyedroppers to add or subtract samples.

2. Choose **White/Black** to see selected pixels in white. Drag the upper triangles on H, S or L to set limits, the lower triangles to soften transitions, or the center to shift the range.

![Hue angle relative to the skin-tone line](./assets/vectorscope.svg)

3. Under **Refine** raise **Denoise** to remove speckles and **Blur** to soften boundaries. Use a mask on this Lumetri instance to exclude unrelated areas with the same color.

4. With **Color/Black** active, right-click in **Window > Lumetri Scopes** and select **Vectorscope YUV**. For skin, compare the cluster angle with the line between red and yellow.

5. Disable the preview and use **Correction** to shift hue or saturation within the key. If the selection flickers in motion, widen its falloff before increasing blur.

![Local hue correction](./assets/before-after.png)
