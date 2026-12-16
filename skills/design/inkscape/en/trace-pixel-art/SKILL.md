---
name: inkscape-trace-pixel-art
title: "Pixel art tracing and diagonal connections"
description: "Resolve ambiguous diagonal pixels before generating smooth or straight boundaries."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Trace Bitmap", "Pixel art", "Voronoi", "B-splines"]
sources:
  - title: "Inkscape · Guide · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 source · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Pixel art tracing and diagonal connections

Resolve ambiguous diagonal pixels before generating smooth or straight boundaries.

1. Select a small pixel image. Open **Path → Trace Bitmap** (**⇧⌥B**, **Shift+Alt+B**) and choose **Pixel art** to reason about pixel adjacency.

2. Increase **Curves** to favor longer continuous runs. Increase **Islands** to discourage isolated single pixels when diagonal connections compete.

![Pixel art tracing and diagonal connections · Diagonal pixels · Stepped edge · B-spline edge](./assets/controls.svg)

3. Adjust the sparse-pixel window radius to change how much neighborhood contributes to a decision. Compare junctions in the preview.

4. Choose **Voronoi** for straight segments or **B-splines** for curved outlines. Preserve staircasing when the stepped contour is significant.
