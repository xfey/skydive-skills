---
name: gimp-gradient-stops
title: "Gradient stops, midpoints and blend space"
description: "Edit color transitions directly on the canvas before committing the fill."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Gradient", "Stops", "Midpoints", "RGB", "CIE Lab"]
sources:
  - title: "GIMP 3.0 — Gradient"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-gradient.html"
  - title: "GIMP 3.0 — Gradients Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-gradient-dialog.html"
---

# Gradient stops, midpoints and blend space

Stops define colors. A midpoint controls where the segment reaches an equal blend of its endpoints.

`Tools > Paint Tools > Gradient` · **G**

1. Disable instant mode. Choose a gradient and drag from start to end. Hold **Cmd** (Windows/Linux **Ctrl**) while dragging for 15° angle steps.
2. Click the line between stops to add one. Select its handle to edit color or enter an exact position from 0 to 100.
3. Drag the midpoint to bias the transition. Moving it toward the start reaches the half blend earlier.

![Endpoints · Stops · Radial shape](./assets/diagram.svg)

4. Compare linear RGB, perceptual RGB and CIE Lab blending. Switch shape to radial to interpret the drag length as radius.
5. Press **Enter** to render. Preserve a custom gradient resource for reuse because the painted layer stores the resulting pixels.
