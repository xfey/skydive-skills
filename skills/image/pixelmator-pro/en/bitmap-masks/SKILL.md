---
name: pixelmator-pro-bitmap-masks
title: "Paint, invert and replace bitmap masks"
description: "Use grayscale to reveal or hide layer detail and separate brush softness from whole-mask feathering."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Bitmap Mask", "Paint", "Image Mask"]
sources:
  - title: "Add and edit bitmap masks in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix9feaf6a04/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Paint, invert and replace bitmap masks

1. Select the layer, then `Layers > Mask button > Add Mask`. The new white thumbnail leaves the entire layer visible. Select that thumbnail before painting.

2. In the bottom toolbar, **Paint Mask** hides areas and **Erase Mask** brings them back. Use Settings to change size, softness and opacity for subsequent strokes.

3. With **Paint** (`B`), press `D` for black and white, then `X` to swap. Black hides, white reveals and gray lets part of the underlying layer show through.

![Black · hide / Gray · partial / White · reveal](./assets/diagram.svg)

4. Use `[` and `]` for diameter or add `⇧` to soften or harden the brush. Lower brush opacity to build up coverage gradually.

5. **Adjust Mask** changes the whole mask. Reduce Density to weaken concealment, raise Feather to widen transitions or click **Invert Mask** to swap visible and hidden regions.

6. Control-click the mask and choose **Replace Image Mask** to derive a new grayscale mask from a file. To use existing artwork, ⌘-drag an image, shape or text onto the target layer.
