---
name: gimp-measure-straighten
title: "Measure angles and straighten with clipping"
description: "Level a reference line while controlling the resulting layer boundary."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Measure", "Sloped edge", "Correction", "Crop result", "Transform"]
sources:
  - title: "GIMP 3.0 — Measure"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-measure.html"
  - title: "GIMP 3.0 — Rotate"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-rotate.html"
---

# Measure angles and straighten with clipping

Measure derives rotation from a line. The orientation setting determines the axis it approaches.

`Tools > Measure`

1. Drag along a known horizontal or vertical edge. Spread the endpoints apart to reduce the angular error of a one-pixel offset.
2. Read the angle and distance in the status bar. Reposition either endpoint to refine the line.
3. Auto chooses the closer axis. Specify horizontal or vertical explicitly when the line is near 45°.

![Sloped edge · Correction · Crop result](./assets/diagram.svg)

4. Choose the transform target and interpolation. Adjust expands bounds, Clip retains old bounds and Crop to result excludes empty corners.
5. Click **Straighten**. For an exact numerical rotation use **Shift+R** and position the rotation center before confirmation.
