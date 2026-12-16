---
name: inkscape-pencil-smoothing
title: "Freehand smoothing and sketch averaging"
description: "Control freehand detail through fitting, repeated strokes and pressure."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pencil Tool", "Smoothing", "Sketch mode", "Pressure"]
sources:
  - title: "Inkscape · Guide · The Pencil Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/pencil-tool.html"
  - title: "Inkscape · 1.4.2 source · pencil-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/pencil-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Freehand smoothing and sketch averaging

Control freehand detail through fitting, repeated strokes and pressure.

1. Choose **Pencil (P)**. Raise **Smoothing** for fewer changes in direction or lower it to retain small gestures. The setting influences the next stroke.

2. Hold **⌥** (**Alt**) and draw successive passes in the same direction. Release the modifier to finish the interpolated sketch.

![Freehand smoothing and sketch averaging · Raw input · Sketch average · Pressure width](./assets/controls.svg)

3. With a pressure device, enable pressure input and set minimum and maximum pressure widths. A nonzero minimum keeps light touches visible.

4. Use **N** to distinguish centerline nodes from live width controls. Edit the fit before converting the result to a fixed outline.
