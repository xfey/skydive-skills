---
name: illustrator-brand-recolor
title: "Recolor Artwork: linked harmonies and global swatches"
description: "Recolor Artwork remaps selected colors on the wheel, while global process swatches synchronize later edits across objects."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Recolor Artwork, global swatches, harmony colors, Color Theme Picker]
sources:
  - title: "Recolor artwork"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/modify-colors/recolor-artwork.html"
  - title: "Recolor options overview"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/modify-colors/recolor-options-overview.html"
  - title: "Create process color swatches"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/use-swatches/create-process-color-swatches.html"
  - title: "Select objects with same fill and stroke"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/select-objects-with-same-fill-and-stroke.html"
---

# Recolor Artwork: linked harmonies and global swatches

The wheel operates on a selection. A global swatch updates every fill or stroke assigned to it in the document.

1. **Open the wheel.** Select artwork with **V** and choose `Edit > Edit Colors > Recolor Artwork`. Drag a handle around the wheel to change hue. In hue/saturation view, drag inward to desaturate.
2. **Link harmony colors.** Enable the chain icon to preserve hue intervals during rotation. Unlink to move one color independently. **Color Theme Picker** samples a palette by clicking or dragging over reference artwork.

![Keep the angular spacing of three hues · Original harmony · Rotate the linked stops](./assets/setup.svg)

3. **Create a swatch.** Click outside the dialog to apply the colors. Select a recolored object, activate its fill and choose `Window > Swatches` > **New Swatch**. Set **Color Type** to **Process Color** and enable **Global**.
4. **Assign explicitly.** Use `Select > Same > Fill Color` and click the swatch. Repeat with **Stroke Color** and the stroke active. Matching color values alone do not create a link.
5. **Update.** Double-click the global swatch and enable **Preview**. Objects using a tint retain their tint percentages when the base color changes.

![One swatch controls multiple objects · Assign the global color · Edit once to update all fills](./assets/result.svg)
