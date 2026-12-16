---
name: inkscape-fillet-chamfer
title: "Corners, fillets and chamfers"
description: "Round or bevel selected vertices with reversible local radii."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Corners", "Fillet", "Chamfer", "Radius"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-fillet-chamfer.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-fillet-chamfer.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Corners, fillets and chamfers

Round or bevel selected vertices with reversible local radii.

1. In **Path → Path Effects**, add **Corners**. Select **Fillet** for an arc or **Chamfer** for a straight cut. Inverse modes turn the corner inward.

2. Use **N** and drag a corner handle along the segment. Enter a radius and unit for matching corners, or use percentage mode for proportional sizing.

![Corners, fillets and chamfers · Sharp vertex · Fillet · Chamfer](./assets/controls.svg)

3. Enable **Change only selected nodes** before entering a shared value for a subset. Short adjacent segments limit how far neighboring corners can extend.

4. Increase **Chamfer steps** for a faceted transition. A single step gives a flat bevel. Return radius to zero to recover a sharp corner.
