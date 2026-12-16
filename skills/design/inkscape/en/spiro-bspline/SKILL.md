---
name: inkscape-spiro-bspline
title: "Spiro and B-spline construction"
description: "Choose between a curve through control points and a smoothed control polygon."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Pen Tool", "Spiro", "BSpline", "Control polygon"]
sources:
  - title: "Inkscape · Guide · The Pen Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/pen-tool.html"
  - title: "Inkscape · 1.4.2 source · lpe-bspline.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-bspline.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Spiro and B-spline construction

Choose between a curve through control points and a smoothed control polygon.

1. In **Pen (B)** choose **Create Spiro path** and place a few well-spaced points. Smooth sections pass through the points with continuously varying curvature.

2. **Shift-click** inserts a corner in a smooth run. Use **N** to reposition the original nodes and observe how neighboring spans react.

![Spiro and B-spline construction · Spiro points · B-spline hull · Corner break](./assets/controls.svg)

3. Choose **Create BSpline path** for a control polygon. Intermediate points pull the curve toward them and need not lie on the result.

4. Open **Path → Path Effects** to edit the live fit. In B-spline mode **Control** (**Ctrl**) snaps handle adjustments to the steps defined by the effect.
