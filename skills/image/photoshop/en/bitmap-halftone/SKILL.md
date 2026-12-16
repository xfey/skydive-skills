---
name: photoshop-bitmap-halftone
title: "Bitmap mode, Halftone Screen frequency and dot shape"
description: "Set dot frequency, angle and output resolution for a one-bit screen, then recover an editable preview."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Bitmap, Halftone Screen, screen print, lpi]
sources:
  - title: "Convert images to Bitmap mode in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-modes/convert-an-image-to-bitmap-mode.html"
  - title: "Convert Bitmap to Grayscale mode in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-modes/convert-a-bitmap-mode-image-to-grayscale-mode.html"
---

# Bitmap mode, Halftone Screen frequency and dot shape

Nominal screen cell pitch in pixels equals **output ppi ÷ frequency in lpi**. In a **600 ppi** bitmap at **50 lpi**, each cell spans about **12 pixels**. Coordinate screening with the printer to avoid a second screen.

1. On a flattened duplicate set the final physical size in `Image > Image Size`. Choose `Image > Mode > Grayscale`, then **8 Bits/Channel**.
2. Press **Cmd+L** (Windows **Ctrl+L**) for **Levels**. Adjust the midtone input to control dot coverage before converting. Choose `Image > Mode > Bitmap`.

![Ink coverage · Highlight, Midtone, Shadow](./assets/diagram.svg)

3. Choose **Halftone Screen** under **Use**. Higher **Frequency** produces finer dots at a fixed resolution. **Angle** rotates the grid. **Shape** controls the dot profile. Try **45°** and **Round** for a single ink.
4. Inspect at **100%**. Save the one-bit TIFF without further resizing. On a copy choose `Image > Mode > Grayscale` with **Size Ratio 1** to preserve the dot grid for coloring.

![Halftone Screen · Output, Frequency, Cell pitch](./assets/settings.svg)

![Halftone screen illustrated before and after](./assets/before-after.png)
