---
name: inkscape-trace-centerline
title: "Centerline tracing and path cleanup"
description: "Convert line art into stroked paths and compare open ends with outline traces."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Trace Bitmap", "Centerline tracing", "Autotrace", "Error threshold"]
sources:
  - title: "Inkscape · Guide · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 source · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Centerline tracing and path cleanup

Convert line art into stroked paths and compare open ends with outline traces.

1. Select the bitmap and open **Path → Trace Bitmap** (**⇧⌥B**, **Shift+Alt+B**). Under **Single scan**, choose **Centerline tracing (autotrace)**.

2. Use this mode for strokes with a clear middle. Ordinary brightness tracing follows both outer edges. Centerlines can branch or terminate at intersections.

![Centerline tracing and path cleanup · Raster stroke · Outline trace · Centerline](./assets/controls.svg)

3. Adjust filter iterations to smooth the input and error threshold to trade detail for simpler curves. Excessive smoothing can join nearby features.

4. Apply and use **N** to inspect open ends. Select two ends and press **Shift+J** to merge them or **⌥J** (**Alt+J**) to bridge them before setting stroke width.
