---
name: inkscape-live-offset
title: "Live Offset joins and miter limits"
description: "Set a measured outline distance and resolve acute corners."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Offset", "LPE", "Join", "Miter limit"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-offset.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-offset.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Live Offset joins and miter limits

Set a measured outline distance and resolve acute corners.

1. Add **Offset** in **Path → Path Effects**. Choose the unit before entering a signed distance. On a closed outline positive values expand and negative values contract.

2. Drag the offset point with **N**. Disable **Live update** for complex inputs to defer recalculation until release.

![Live Offset joins and miter limits · Offset distance · Round join · Bevel join](./assets/controls.svg)

3. Set **Join** to rounded, beveled or mitered. A miter extends the two straight edges to their intersection and grows long at acute angles.

4. Reduce the miter limit to cut back spikes. **Force miter** overrides that limit. Inspect narrow recesses after increasing the distance.
