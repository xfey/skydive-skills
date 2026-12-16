---
name: inkscape-spray-instances
title: "Spray copies, clones and merged paths"
description: "Control how scattered instances relate to their source and neighbors."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Spray Tool", "Copies", "Clones", "Scatter"]
sources:
  - title: "Inkscape · Guide · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 source · spray-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/spray-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Spray copies, clones and merged paths

Control how scattered instances relate to their source and neighbors.

1. Select source objects, then choose **Spray (A)**. Copy mode creates independent items. Clone mode keeps geometry linked to the originals.

2. Choose the single-path mode for compatible silhouettes that should merge. This removes the ability to move each sprayed mark separately.

![Spray copies, clones and merged paths · Random copies · Linked clones · Single path](./assets/controls.svg)

3. Adjust brush width for coverage and population for density. Scatter controls the spread about the preferred distance from the brush center.

4. Set rotation and scale variation independently. Enable overlap prevention when marks should remain separated, allowing extra room for their bounds.
