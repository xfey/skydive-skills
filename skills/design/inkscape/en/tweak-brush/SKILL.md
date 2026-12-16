---
name: inkscape-tweak-brush
title: "Tweak brush influence and fidelity"
description: "Apply local transformations or sculpt contours across selected objects."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Tweak Tool", "Width", "Force", "Fidelity"]
sources:
  - title: "Inkscape · Guide · The Tweak Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tweak-tool.html"
  - title: "Inkscape · 1.4.2 source · tweak-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/tweak-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Tweak brush influence and fidelity

Apply local transformations or sculpt contours across selected objects.

1. Select objects, switch to **Tweak (W)** and choose an object mode for moving, scaling or rotating whole items under the brush.

2. Set **Width** for the affected radius and **Force** for the rate of change. Several low-force passes accumulate gradually.

![Tweak brush influence and fidelity · Object motion · Push contour · Roughen](./assets/controls.svg)

3. Use a path mode to push, shrink or roughen local edges. This can convert shapes to paths. Raise **Fidelity** to preserve more contour detail at higher node cost.

4. Choose a color mode and enable only the channels that should change. Hold **Shift** to reverse directional modes such as shrink and grow.
