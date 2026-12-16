---
name: inkscape-box-perspective
title: "3D boxes and shared vanishing points"
description: "Control parallel axes, depth and perspective across multiple boxes."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["3D Box Tool", "Perspective", "Vanishing point", "Depth"]
sources:
  - title: "Inkscape · Guide · 3D-Boxes"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/3d-boxes.html"
  - title: "Inkscape · 1.4.2 source · box3d-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/box3d-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# 3D boxes and shared vanishing points

Control parallel axes, depth and perspective across multiple boxes.

1. Use **3D Box (Shift+F4)** and drag to draw a box. Hold **Shift** during creation to adjust depth along the third axis.

2. Toggle each toolbar axis between finite and infinite. A finite vanishing point produces convergence. An infinite axis uses parallel lines at a specified angle.

![3D boxes and shared vanishing points · Parallel axes · Vanishing point · Box depth](./assets/controls.svg)

3. Drag a vanishing point to change every box sharing that perspective. **Shift-drag** a shared point to separate the selected box’s perspective.

4. Use corner handles to change dimensions. Keep the box intact while editing perspective, since ungrouping exposes faces as independent objects.
