---
name: gimp-align-distribute
title: "Alignment anchors and equal gaps"
description: "Align selected layers or paths to a reference and distribute unequal bounds."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Align and Distribute", "Targets", "Center line", "Equal gaps", "Transform"]
sources:
  - title: "GIMP 3.0 — Align and Distribute"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-align.html"
  - title: "GIMP 3.0 — Snap to Equidistance"
    url: "https://docs.gimp.org/3.0/en/gimp-view-snap-to-equidistance.html"
---

# Alignment anchors and equal gaps

A target anchor is the point that moves. The reference specifies where it lands.

`Tools > Transform Tools > Align and Distribute` · **Q**

1. Select several rows in Layers or Paths and enable that target type in Tool Options. GIMP 3.0 uses dialog selections here.
2. Use content extents to ignore transparent padding. Leave this disabled to align the entire layer rectangles.
3. Choose a reference such as the image. Pick the center of the nine-point control for centers or an edge point for flush alignment.

![Targets · Center line · Equal gaps](./assets/diagram.svg)

4. Press a horizontal or vertical alignment button. To center both axes use the two center commands in succession.
5. For three or more targets distinguish equal anchor spacing from equal edge gaps. Use `View > Snap to Equidistance` for interactive spacing.
