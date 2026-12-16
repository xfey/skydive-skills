---
name: inkscape-eraser-modes
title: "Eraser deletion, cutting and clipping"
description: "Choose between removing whole items, subtracting geometry and hiding areas."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Eraser Tool", "Delete", "Cut", "Clip"]
sources:
  - title: "Inkscape · Guide · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 source · eraser-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/eraser-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Eraser deletion, cutting and clipping

Choose between removing whole items, subtracting geometry and hiding areas.

1. Select targets to restrict edits, then press **Shift+E** for the **Eraser Tool**. With no selection the gesture can affect other accessible objects.

2. In object deletion mode a single touch removes the entire object. Brush width does not define a surviving contour.

![Eraser deletion, cutting and clipping · Delete item · Cut geometry · Clip area](./assets/controls.svg)

3. In cut mode the swept area is subtracted. Set width and enable splitting of cut items to separate disconnected pieces.

4. Use clip mode for reversible hiding, including on images. Inspect the resulting clip before using **Object → Clip → Release Clip** to restore hidden content.
