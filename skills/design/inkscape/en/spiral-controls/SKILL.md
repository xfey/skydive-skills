---
name: inkscape-spiral-controls
title: "Spiral turns and divergence"
description: "Change spacing between coils and trim the spiral from its inner end."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Spiral Tool", "Turns", "Divergence", "Inner Radius"]
sources:
  - title: "Inkscape · Guide · Spirals"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/spirals.html"
  - title: "Inkscape · 1.4.2 source · spiral-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/spiral-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Spiral turns and divergence

Change spacing between coils and trim the spiral from its inner end.

1. Choose **Spiral (I)** and drag outward. Use **Turns** for revolutions including fractional turns.

2. Set divergence to **1** for even radial steps. Above 1 the coils crowd near the center. Below 1 they crowd near the rim.

![Spiral turns and divergence · Even pitch · Divergence · Inner radius](./assets/controls.svg)

3. Increase **Inner Radius** to omit the start of the curve. Drag the inner handle to wind or unwind from that end.

4. Drag the outer handle to add turns. Hold **Shift** while dragging it to scale and rotate while retaining the turn count.
