---
name: inkscape-linear-gradient
title: "Linear gradients and shared stops"
description: "Set gradient direction, stop offsets and repeat behavior for a fill or stroke."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Gradient Tool", "Linear gradient", "Stops", "Repeat"]
sources:
  - title: "Inkscape · Guide · Creating Gradients"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-gradients.html"
  - title: "Inkscape · 1.4.2 source · gradient-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/gradient-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Linear gradients and shared stops

Set gradient direction, stop offsets and repeat behavior for a fill or stroke.

1. Use **Gradient (G)** and choose linear plus fill or stroke in the toolbar. Drag from the first color toward the last. **Control** (**Ctrl**) constrains angle.

2. Double-click the gradient line to add a stop. Select two adjacent stops and press **Shift+I** to insert between them. Set color and alpha per stop.

![Linear gradients and shared stops · Gradient vector · Stop offsets · Reflected](./assets/controls.svg)

3. Drag an intermediate stop or set its offset numerically from 0 to 1. **Shift+R** reverses the gradient. **Shift-drag** separates coincident handles.

4. Use **Repeat** to tile or reflect beyond the end stops. Enable gradient linking to propagate stop edits across objects using the same definition.
