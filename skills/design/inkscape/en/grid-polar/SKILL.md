---
name: inkscape-grid-polar
title: "Grid and circular arrangements"
description: "Arrange independent objects by cell alignment or angular position on an ellipse."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Align and Distribute", "Arrange", "Grid", "Circular", "Polar"]
sources:
  - title: "Inkscape · Guide · Align and Distribute"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/align-and-distribute.html"
  - title: "Inkscape · 1.4.2 source · polar-arrange-tab.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/polar-arrange-tab.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Grid and circular arrangements

Arrange independent objects by cell alignment or angular position on an ellipse.

1. Open **Object → Align and Distribute** (**⇧⌘A**, **Ctrl+Shift+A**) and choose the grid arrangement. Enter rows or columns to establish capacity.

2. Set cell dimensions and gaps. Use the cell alignment buttons to place smaller objects consistently within larger cells.

![Grid and circular arrangements · Grid cells · Ellipse anchors · Rotate objects](./assets/controls.svg)

3. In **Circular**, choose the first or last selected ellipse as the guide, or enter center, radii and start/end angles. Equal radii give a circle.

4. Choose a bounding-box anchor or each object’s rotation center. Enable **Rotate objects** to turn each item with its angular position, then apply the arrangement.
