---
name: inkscape-ellipse-arcs
title: "Ellipses, arcs and chords"
description: "Switch the closure of a partial ellipse without converting it to a path."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Ellipse/Arc Tool", "Arc", "Chord", "Sector"]
sources:
  - title: "Inkscape · Guide · Circles, Ellipses and Arcs"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/circles-ellipses-and-arcs.html"
  - title: "Inkscape · 1.4.2 source · arc-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/arc-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Ellipses, arcs and chords

Switch the closure of a partial ellipse without converting it to a path.

1. Drag with **Ellipse/Arc (E)**. Hold **Control** (**Ctrl**) to constrain proportions or **Shift** to draw from the center.

2. Drag a round endpoint outside the ellipse for a sector or inside for an open arc. Set start and end angles numerically for precision.

![Ellipses, arcs and chords · Open arc · Chord · Sector](./assets/controls.svg)

3. The chord mode joins endpoints directly. A sector joins both to the center. An open arc has no closing stroke even if a fill spans the gap.

4. Remove fill to inspect the actual stroke. Use the whole-ellipse button to reset both endpoints without losing the radii.
