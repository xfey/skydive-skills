---
name: inkscape-png-resolution
title: "PNG dimensions, DPI and transparency"
description: "Calculate raster dimensions and preserve an alpha channel at export."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["PNG", "DPI", "Image Size", "RGBA"]
sources:
  - title: "Inkscape · Guide · Exporting a PNG File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-png.html"
  - title: "Inkscape · 1.4.2 source · png-output.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/png-output.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# PNG dimensions, DPI and transparency

Calculate raster dimensions and preserve an alpha channel at export.

1. Open **File → Export** (**⇧⌘E**, **Ctrl+Shift+E**), choose PNG and fix the export area before editing **Image Size**.

2. For SVG dimensions in CSS pixels, **output pixels = width × DPI / 96**. A 480 px area becomes 960 pixels at 192 DPI. For millimeters divide by 25.4 and multiply by DPI.

![PNG dimensions, DPI and transparency · SVG width · 96 DPI · 192 DPI](./assets/controls.svg)

3. Enter a target pixel width to update the linked height and DPI. Fractional pixel boundaries can soften straight edges even at the intended size.

4. Set background alpha to zero for transparency and select an RGBA option in the PNG format settings. An opaque rectangle in the drawing still covers that background.
