---
name: inkscape-perspective-envelope
title: "Perspective and four-corner deformation"
description: "Map a rectangular boundary into a projective or stretched quadrilateral."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Perspective/Envelope", "LPE", "Corner handles", "Projection"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-perspective-envelope.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-perspective-envelope.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Perspective and four-corner deformation

Map a rectangular boundary into a projective or stretched quadrilateral.

1. Add **Perspective/Envelope** in **Path → Path Effects**. Switch to **N** to display four corner handles.

2. Choose **Perspective** for straight-line convergence. Narrow one edge to make distances compress toward that side.

![Perspective and four-corner deformation · Original grid · Perspective · Envelope](./assets/controls.svg)

3. Choose **Envelope deformation** to stretch between corners. Enable mirrored movements for paired adjustments and avoid crossing opposite edges.

4. Hold **Control** (**Ctrl**) to constrain a corner to axes. **Control+⌥-click** (**Ctrl+Alt+click**) resets that corner.
