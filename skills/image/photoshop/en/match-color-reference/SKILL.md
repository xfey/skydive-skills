---
name: photoshop-match-color-reference
title: "Match Color source, target and selection statistics"
description: "Use corresponding patches for Match Color statistics while applying the result across the destination frame."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Match Color, reference, Image Statistics, Fade]
sources:
  - title: "Match colors between images in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/selective-color-adjustments/match-color-between-two-images.html"
  - title: "Match colors between layers in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/selective-color-adjustments/match-color-of-two-layers-in-the-same-image.html"
  - title: "How to match colors between images in Photoshop the easy way - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-match-colors-between-images-in-photoshop-the-easy-way/"
---

# Match Color source, target and selection statistics

In RGB documents, **Match Color** uses the source as a reference and changes the active target layer. Sampling selections and the area receiving the adjustment are separate controls.

1. In the source document use **Lasso (L)** to select a representative tonal range. Leave it selected. Skip this step to sample the whole source.
2. Duplicate the target pixel layer with **Cmd+J** (Windows **Ctrl+J**). Select the corresponding area. Choose `Image > Adjustments > Match Color` or press **Cmd+F** (Windows **Ctrl+F**) and search for `Match Color`.
3. Under **Image Statistics** set **Source** to the reference document and **Layer** to **Merged**. Enable **Use Selection in Source to Calculate Colors** and **Use Selection in Target to Calculate Adjustment**.

![Matching samples · Reference patch, Target patch, Full-frame result](./assets/diagram.svg)

4. Check **Ignore Selection when Applying Adjustment** for full-frame output. Leave it off to change only the target selection.
5. **Luminance** changes brightness and **Color Intensity** controls saturation. Both range from **1–200** with default **100**. **Fade** blends back the original. **Neutralize** removes a cast.

![Image Statistics · Source selection, Target selection, Ignore selection](./assets/settings.svg)
