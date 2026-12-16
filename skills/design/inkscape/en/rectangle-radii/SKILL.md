---
name: inkscape-rectangle-radii
title: "Rectangle radii and scaling"
description: "Control horizontal and vertical corner radii independently of the rectangle size."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Rectangle Tool", "Rx", "Ry", "Rounded corners"]
sources:
  - title: "Inkscape · Guide · Squares and Rectangles"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/squares-and-rectangles.html"
  - title: "Inkscape · 1.4.2 source · rect-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/rect-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Rectangle radii and scaling

Control horizontal and vertical corner radii independently of the rectangle size.

1. Draw with **Rectangle (R)**. Hold **Control** (**Ctrl**) for a square or integer ratio and **Shift** to draw from the center.

2. Drag a square handle to change dimensions. Drag the circular handle down, then move the second circular handle sideways to separate the radii.

![Rectangle radii and scaling · Size handles · Equal radii · Independent radii](./assets/controls.svg)

3. Enter **Rx** and **Ry** numerically. A circular corner uses equal values. Each visible radius is capped at half its corresponding dimension.

4. Use the sharp-corner button to clear rounding. When resizing with **S**, toggle corner scaling to retain the original radii across different sizes.
