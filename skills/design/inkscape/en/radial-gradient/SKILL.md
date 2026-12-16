---
name: inkscape-radial-gradient
title: "Radial gradient focus and elliptical radii"
description: "Move the highlight away from the geometric center and control falloff."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Gradient Tool", "Radial gradient", "Focus", "Radius"]
sources:
  - title: "Inkscape · Guide · Creating Gradients"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-gradients.html"
  - title: "Inkscape · 1.4.2 source · gradient-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/gradient-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Radial gradient focus and elliptical radii

Move the highlight away from the geometric center and control falloff.

1. Choose **Gradient (G)**, radial mode and the target paint channel. Drag from the intended center to the outer radius.

2. Move the center handle to translate the gradient. Drag either outer handle to change an axis and rotate the ellipse.

![Radial gradient focus and elliptical radii · Center · Two radii · Offset focus](./assets/controls.svg)

3. **Shift-drag** the coincident focus away from the center. The first stop now originates off-center while the outer ellipse remains fixed.

4. Select an intermediate stop on either radius to adjust the shared transition. For a fade, reduce the final stop’s alpha while keeping its color.
