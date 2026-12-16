---
name: inkscape-eps-export
title: "EPS levels and transparency limits"
description: "Prepare single-page PostScript artwork and control bitmap fallback."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["EPS", "PostScript", "Transparency", "Rasterization DPI"]
sources:
  - title: "Inkscape · Guide · Exporting to other File Formats"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-other-formats.html"
  - title: "Inkscape · 1.4.2 source · cairo-ps-out.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/cairo-ps-out.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# EPS levels and transparency limits

Prepare single-page PostScript artwork and control bitmap fallback.

1. For a one-page document use **File → Save a Copy** (**⇧⌥⌘S**, **Ctrl+Shift+Alt+S**) and choose **Encapsulated PostScript**. To isolate one area of a larger file choose EPS in **File → Export**.

2. Choose level 3 for modern PostScript shading support. Restrict to level 2 when required by the receiver. More effects may need raster fallback.

![EPS levels and transparency limits · EPS bounds · Outline type · Raster fallback](./assets/controls.svg)

3. Choose font embedding or conversion to paths under text output options. Converting glyphs avoids substitution when the receiver lacks the typeface.

4. EPS lacks live alpha transparency. Prepare the intended backdrop and set rasterization DPI for filter effects. Increasing DPI sharpens rasterized parts and increases file size.
