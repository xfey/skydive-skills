---
name: photoshop-export-color-lut
title: "Color Lookup Tables and CUBE LUT export"
description: "Package a global color grade as a 3D LUT and compare it with the original adjustments in Difference mode."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Color Lookup, LUT, CUBE, grading, Difference]
sources:
  - title: "Export color lookup tables in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/save-and-export/export-files-to-different-formats/export-color-lookup-tables.html"
  - title: "Adjust color and tone with Curves adjustment  | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-corrections/adjust-color-and-tone-with-curves.html"
  - title: "How to Make a LUT In Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/make-lut-photoshop/"
---

# Color Lookup Tables and CUBE LUT export

A LUT maps each input color to one output. Exclude vignettes, grain, local masks and sharpening from the export document.

1. Start with a flattened RGB duplicate containing a **Background** layer. Add **Curves** and **Selective Color** above it. Keep adjustment masks white.
2. Choose `File > Export > Color Lookup Tables`. Enter a description, choose **32 Grid Points** and **CUBE**. Use **64** for steeper curves at the cost of a larger file.
3. Stamp the visible result with **Shift+Option+Cmd+E** (Windows **Shift+Alt+Ctrl+E**) and hide it. Hide the original adjustments. Directly above Background add `Layer > New Adjustment Layer > Color Lookup`.

![Lookup table · Input colors, 3D grid, Mapped colors](./assets/diagram.svg)

4. Choose **Load 3D LUT** and select the cube. Show the stamp on top and set it to **Difference**. Near-black indicates a close match. Large bright shapes suggest a local effect or a double grade.
5. Hide the stamp. On other shots use the same RGB profile and tune **Color Lookup** opacity.

![Comparison stack · Stamp, Original adjustments, Color Lookup](./assets/settings.svg)
