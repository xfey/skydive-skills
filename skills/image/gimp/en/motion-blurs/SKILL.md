---
name: gimp-motion-blurs
title: "Linear, circular and zoom motion blur"
description: "Choose a straight trajectory, angular rotation or radial streaks."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Linear Motion Blur", "Circular Motion Blur", "Zoom Motion Blur", "Angle", "Filters"]
sources:
  - title: "GIMP 3.0 — Linear Motion Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-motion-blur-linear.html"
  - title: "GIMP 3.0 — Circular Motion Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-motion-blur-circular.html"
  - title: "GIMP 3.0 — Zoom Motion Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-motion-blur-zoom.html"
---

# Linear, circular and zoom motion blur

The three filters differ in how the blur direction changes across the image.

`Filters > Blur > Linear Motion Blur`

1. For constant direction set length in pixels and angle in degrees. Drag the on-canvas line to match the motion axis.
2. Use `Filters > Blur > Circular Motion Blur` for rotation. Position its center before adjusting the angular sweep.
3. At the same rotation angle streaks lengthen with distance from the center. Inspect the farthest corner for excessive blur.

![Linear · Circular · Zoom](./assets/diagram.svg)

4. Use `Filters > Blur > Zoom Motion Blur` for streaks radiating from a point. Set the center first and raise the blurring factor gradually.
5. Check layer boundaries for clipped trails. Expand the layer or apply the filter to a larger copy before masking the result.
