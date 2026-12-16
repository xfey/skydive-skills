---
name: illustrator-trace-cleanup
title: "Image Trace: threshold, noise, expansion and path simplification"
description: "Image Trace balances pixel classification and path detail before expansion, then Simplify reduces anchors on selected contours."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Image Trace, Threshold, Noise, Expand, Simplify]
sources:
  - title: "Vectorize images using Image Trace"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/trace-images-to-convert-raster-into-vector-artwork.html"
  - title: "Image Trace panel options"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/image-trace-panel-options.html"
  - title: "Edit tracing results"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-image-trace-results.html"
  - title: "Manually simplify paths"
    url: "https://helpx.adobe.com/illustrator/desktop/draw-shapes-and-paths/modify-paths/manually-simplify-paths.html"
---

# Image Trace: threshold, noise, expansion and path simplification

A live trace retains its raster source and tracing options. Expand when individual paths need editing.

1. **Classify pixels.** Select a raster image and open `Window > Image Trace`. Choose **Mode > Black and White** and enable **Preview**. Start **Threshold** at 128. Higher values turn more pixels black, lower values reopen narrow white gaps.
2. **Filter noise.** Under **Advanced**, **Noise** sets the size of the pixel areas to ignore. Try **1–10 px** for low-resolution images or **20–50 px** for high-resolution ones. Larger values discard more small details.

![Black and white threshold · Too high · opening closes · Lower · white gap survives](./assets/setup.svg)

3. **Fit edges.** Raise **Paths** for a tighter fit or lower it to smooth irregularities. Raise **Corners** to preserve sharper turns. Use **Ignore Color** with white to omit white shapes.
4. **Expand.** Click **Expand** to commit the trace. Ungroup with **Shift+Cmd+G** (Windows **Shift+Ctrl+G**) to remove stray shapes. Retain compound paths that define holes.
5. **Simplify selectively.** Select a rough contour and choose `Object > Path > Simplify`. Compare anchor counts and reduce simplification if corners shift or openings close.

![Clean the expanded outline · Dust and excess anchors · Fewer anchors, intact counter](./assets/result.svg)
