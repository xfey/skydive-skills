---
name: inkscape-live-tiling
title: "Tiling gaps and interpolated transforms"
description: "Build a live rectangular repeat with varying offsets, rotation and scale."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Tiling", "LPE", "Gap X", "Gap Y", "Offset"]
sources:
  - title: "Inkscape · Guide · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 source · lpe-tiling.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-tiling.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Tiling gaps and interpolated transforms

Build a live rectangular repeat with varying offsets, rotation and scale.

1. Add **Tiling** under **Path → Path Effects**. Set rows and columns, then choose a unit for horizontal and vertical gaps.

2. Choose row or column offset and enter a percentage. A 50% row shift creates a half-width stagger.

![Tiling gaps and interpolated transforms · Rows and columns · Row offset · Scale progression](./assets/controls.svg)

3. Interpolate scale or rotation along X, Y or both axes to vary successive tiles. Reducing gaps may be less effective with rotated items.

4. Enable **Split elements** for individual styling. Edit the original path to propagate contour changes through the array.
