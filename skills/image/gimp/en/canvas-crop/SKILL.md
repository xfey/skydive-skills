---
name: gimp-canvas-crop
title: "Crop boundaries and recoverable canvas"
description: "Trim the visible frame while retaining source pixels outside it."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Crop", "Delete cropped pixels", "Show All", "Canvas Size", "Transform"]
sources:
  - title: "GIMP 3.0 — Crop"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-crop.html"
  - title: "GIMP 3.0 — Show All"
    url: "https://docs.gimp.org/3.0/en/gimp-view-show-all.html"
  - title: "GIMP 3.0 — Fit Canvas to Layers"
    url: "https://docs.gimp.org/3.0/en/gimp-image-resize-to-layers.html"
---

# Crop boundaries and recoverable canvas

Canvas size sets the exported frame. Layer boundaries can extend beyond that frame.

`Tools > Transform Tools > Crop` · **Shift+C**

1. Leave the selected-layers-only option off for a canvas crop. Drag the frame and set a fixed aspect ratio or numerical dimensions.
2. Leave **Delete cropped pixels** off and press **Enter**. GIMP retains off-canvas layer data in XCF, a workflow available since 2.10.20.
3. Use `View > Show All` to inspect the overflow. `Image > Fit Canvas to Layers` expands the canvas to include all layer bounds.

![Crop frame · Overflow · Fit layers](./assets/diagram.svg)

4. Enable deletion only when the discarded pixels should actually be removed. Expanding the canvas later cannot reconstruct them.
5. For padding use `Image > Canvas Size` and position the existing content. Resizing the canvas alone leaves pixel scale unchanged.
