---
name: illustrator-trace-cleanup
title: "Trace a scanned ink mark into clean paths"
description: "Tune threshold and noise before expanding, then simplify selected contours without closing small counters."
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

# Trace a scanned ink mark into clean paths

Watch the narrowest white gap and thinnest ink stroke in the stamp as you trace.

1. Select the scan and open `Window > Image Trace`. Set **Mode > Black and White** and enable **Preview**. Start **Threshold** at **128**. Raise it for broken ink or lower it for blocked openings.
2. In **Advanced** start **Noise** at **20 px** for a high-resolution scan or **3 px** for a small bitmap. Raise it until dust disappears, watching small punctuation.

![Threshold changes the ink boundary · Too high · opening closes · Lower · white gap survives](./assets/setup.svg)

3. Reduce **Paths** to smooth chatter. Increase **Corners** only where sharp turns round off. Set **Ignore Color** to white for a transparent background.
4. Click **Expand** once the silhouette works. Ungroup with **Shift+Cmd+G** (Windows **Shift+Ctrl+G**). Delete isolated debris while preserving compound paths around holes.
5. Select only a noisy contour and choose `Object > Path > Simplify`. Compare the point count and stop reducing as soon as the narrow opening begins to deform.

![Clean the expanded outline · Dust and excess anchors · Fewer anchors, intact counter](./assets/result.svg)
