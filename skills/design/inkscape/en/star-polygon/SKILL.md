---
name: inkscape-star-polygon
title: "Star spokes and polygon rounding"
description: "Adjust radial depth, angular twist and corner curvature parametrically."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Star/Polygon Tool", "Spoke Ratio", "Rounded", "Randomized"]
sources:
  - title: "Inkscape · Guide · Stars and Polygons"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/stars-and-polygons.html"
  - title: "Inkscape · 1.4.2 source · star-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/star-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Star spokes and polygon rounding

Adjust radial depth, angular twist and corner curvature parametrically.

1. Use **Star/Polygon (Shift+F9)**. Choose polygon or star and enter the number of corners. A star alternates outer and inner vertices.

2. **Spoke Ratio** equals inner radius divided by outer radius. Reducing it deepens recesses. Drag the inner handle sideways to twist the spokes.

![Star spokes and polygon rounding · Polygon · Spoke ratio · Rounding](./assets/controls.svg)

3. Hold **Control** (**Ctrl**) while dragging the inner handle to suppress twist. **Shift-drag** a handle to change rounding.

4. **⌥-drag** (**Alt+drag**) varies randomization. Return **Randomized** and **Rounded** to zero for regular straight edges.
