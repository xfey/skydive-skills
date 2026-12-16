---
name: inkscape-selector-handles
title: "Scale, skew and rotation centers"
description: "Switch handle sets and move the pivot independently of object geometry."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Selector Tool", "Scale", "Skew", "Rotation center"]
sources:
  - title: "Inkscape · Guide · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 source · modifiers.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/modifiers.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Scale, skew and rotation centers

Switch handle sets and move the pivot independently of object geometry.

1. Click with **Selector (S)**. Drag a corner to scale both axes or a side handle for one axis. Hold **Control** (**Ctrl**) to keep proportions, **Shift** to scale about the center.

2. Use the toolbar switches to decide whether stroke width, rounded corners, gradients and patterns scale with the object.

![Scale, skew and rotation centers · Scale handles · Skew · External pivot](./assets/controls.svg)

3. Click the selected object again. Drag a curved corner arrow to rotate or a side arrow to skew. **Control** (**Ctrl**) steps through angle increments, normally 15°.

4. Drag the crosshair to place the rotation center outside the bounds if needed. **Shift-click** the crosshair to reset it to the center.
