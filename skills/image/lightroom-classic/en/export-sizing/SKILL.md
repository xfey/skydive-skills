---
name: lightroom-classic-export-sizing
title: "Export dimensions, color space and output sharpening"
description: "Export combines format, pixel limits, resampling and medium-specific sharpening in one rendered file."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Export", "Image Sizing", "sRGB", "Output Sharpening"]
sources:
  - title: "How to export Lightroom Classic files to disk or CD"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
  - title: "How to manage color in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/workspace/color-management.html"
  - title: "What PPI setting should I enter in the Export dialog? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/ppi-setting-enter-export-dialog/"
---

# Export dimensions, color space and output sharpening

**Cmd+Shift+E** (Windows **Ctrl+Shift+E**) opens **File > Export**. Choose **Hard Drive** and an output folder. **Original** copies source data. Select a rendered format for visible edits.

1. Under **File Settings** try JPEG quality 80–90 and sRGB for general screens. For further editing use 16-bit TIFF and a color space the receiving editor supports.
2. In **Image Sizing > Resize to Fit**, **Long Edge** handles mixed orientations. **Width & Height** fits inside a box, preserving the crop ratio. **Don't Enlarge** caps smaller inputs.

![6000 × 4000 · Long edge 2400 · 2400 × 1600](./assets/controls.svg)

3. When specifying pixels, changing ppi leaves pixel count unchanged. With inches, **pixels = inches × ppi**. At 300 ppi, 6 × 4 inches means 1800 × 1200 pixels.
4. Set **Output Sharpening** to Screen, Matte or Glossy at the final size. Under **Metadata** choose the required fields and remove location or person information when appropriate.
