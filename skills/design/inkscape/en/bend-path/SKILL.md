---
name: inkscape-bend-path
title: "Bend path and width mapping"
description: "Warp an entire outline along a single editable spine."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Bend", "Bend path", "Width", "Linked path"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-bendpath.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-bendpath.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Bend path and width mapping

Warp an entire outline along a single editable spine.

1. Select the geometry to deform and add **Bend** in **Path → Path Effects**. The bend path controls the longitudinal axis.

2. Click the on-canvas edit button by **Bend path**. Use **N** to drag segments or add nodes to the spine independently of the source outline.

![Bend path and width mapping · Source outline · Bend path · Bent outline](./assets/controls.svg)

3. Paste a copied curve into the parameter for a fixed spine, or use the link button to follow changes in the external path.

4. Adjust width perpendicular to the spine. Enable **Original path is vertical** for vertical artwork. Reduce width where an inside curve folds over itself.
