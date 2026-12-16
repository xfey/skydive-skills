---
name: inkscape-power-stroke
title: "Power stroke width points"
description: "Shape a variable-width outline on an editable centerline."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Power stroke", "Variable width", "Offset points", "Interpolation"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-powerstroke.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-powerstroke.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Power stroke width points

Shape a variable-width outline on an editable centerline.

1. Add **Power stroke** from **Path → Path Effects**. Use **N** to expose the diamond width points alongside the original nodes.

2. Drag along the path to change a point’s position or across the path to change local thickness. **Shift-click** a diamond for numeric input.

![Power stroke width points · Centerline · Width points · Interpolation](./assets/controls.svg)

3. **Control-click** (**Ctrl+click**) a width point to add another, then drag it apart. **Control+⌥-click** (**Ctrl+Alt+click**) removes one.

4. Use **Smoothing type** to interpolate linearly or smoothly between widths. Set end caps separately to finish the generated outline.
