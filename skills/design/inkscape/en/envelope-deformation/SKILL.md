---
name: inkscape-envelope-deformation
title: "Curved envelope boundaries"
description: "Deform a shape with four independent boundary curves."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Envelope Deformation", "Bend path", "LPE", "Boundary curves"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-envelope.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-envelope.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Curved envelope boundaries

Deform a shape with four independent boundary curves.

1. Choose **Path → Path Effects** and add **Envelope Deformation**. The effect supplies separate top, right, bottom and left bend paths.

2. Enable the top and bottom pair. Click the edit button beside one boundary and drag its segments with **N** to bow that edge.

![Curved envelope boundaries · Four sides · Top bend path · Curved envelope](./assets/controls.svg)

3. Enable left and right for lateral shaping. Keep shared corner endpoints consistent to avoid sharp folds near the corners.

4. Paste a copied path into an individual side to reuse a precise contour. Reset only that side to isolate an unwanted distortion.
