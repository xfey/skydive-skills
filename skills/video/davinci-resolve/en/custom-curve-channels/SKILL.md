---
name: davinci-resolve-custom-curve-channels
title: "Custom Curves channel linking and intensity"
description: "Shape contrast with anchored points, unlink RGB channels and scale a correction without moving its points."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Custom Curves", "YRGB", "contrast", "Gang"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3108–3117"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3108"
---

# Custom Curves channel linking and intensity

The diagonal maps input levels on the horizontal axis to equal output levels on the vertical axis. Steeper sections expand contrast. Flat sections collapse tonal differences.

1. On Color (**Shift+6**), open `Curves > Custom`. Choose `Default Anchors` in the palette menu or click the diagonal to add points. Right-click a point to remove it.

2. Hold the midpoint, lower the lower quarter and raise the upper quarter to build an S-curve. Move the left endpoint upward for a raised black floor.

3. Disable the chain-shaped `Gang` button. Select **Y** for luminance or **R**, **G**, **B** for a single channel. Lowering blue in a range shifts it toward yellow.

![S-shaped contrast and a blue curve below the diagonal](./assets/diagram.svg)

4. Use the palette menu’s `Copy to Red/Green/Blue` commands to duplicate a curve into another channel. This replaces its previous shape.

5. The per-channel intensity sliders mix the curves with identity. **100** applies the drawn curve fully and **0** neutralizes it without deleting points.
