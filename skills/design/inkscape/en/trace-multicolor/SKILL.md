---
name: inkscape-trace-multicolor
title: "Multicolor scans and stacked paths"
description: "Control quantized colors, overlap and background removal in bitmap tracing."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Trace Bitmap", "Multicolor", "Colors", "Stack", "Remove background"]
sources:
  - title: "Inkscape · Guide · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 source · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Multicolor scans and stacked paths

Control quantized colors, overlap and background removal in bitmap tracing.

1. Open **Path → Trace Bitmap** (**⇧⌥B**, **Shift+Alt+B**) on an image and choose **Multicolor**. **Colors** quantizes the palette. **Grays** uses gray tones and **Brightness steps** traces successive thresholds.

2. Increase **Scans** to retain more tones at the cost of additional paths. Use the slower Autotrace option to compare a different color-fitting algorithm.

![Multicolor scans and stacked paths · Quantized colors · Stack scans · Separate regions](./assets/controls.svg)

3. Enable **Stack** to overlap regions and reduce seams. Disable it for adjacent pieces. **Remove background** drops the bottom scan, which can include wanted regions of the same color.

4. Adjust speckle suppression, corner smoothing and optimization in the available options. Apply, then ungroup with **⇧⌘G** (**Ctrl+Shift+G**) to edit individual scans.
