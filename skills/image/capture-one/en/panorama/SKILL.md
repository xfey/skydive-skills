---
name: capture-one-panorama
title: "Panorama overlap, projection and stitch size"
description: "Panorama Stitch projects overlapping RAW frames onto a common surface and outputs a linear DNG."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Stitch to Panorama", "Spherical", "Cylindrical", "Panini", "Perspective"]
sources:
  - title: "Panorama Stitching overview"
    url: "https://support.captureone.com/hc/en-us/articles/4410022364433-Panorama-Stitching-overview"
  - title: "Panorama Stitching Best Practice"
    url: "https://support.captureone.com/hc/en-us/articles/4413050000785-Panorama-Stitching-Best-Practice"
---

# Panorama overlap, projection and stitch size

Panorama Stitch projects overlapping RAW frames onto a common surface and outputs a linear DNG.

1. Lock focal length, focus, aperture and exposure. Rotate around the lens entrance pupil where possible and retain **20–40%** overlap between adjacent frames.

2. Select the RAW frames and right-click **Stitch to Panorama**. Compare projections in the preview before choosing output size.

![Overlap (20–40%) · Cylindrical (Wide single row) · Spherical (Multiple rows)](./assets/controls.svg)

3. Choose **Spherical** for multiple rows or **Cylindrical** for a single sweep wider than about 100°. **Perspective** suits narrower fields. **Panini** favors verticals and a central vanishing point.

4. Check the predicted pixel dimensions. Reduce **Stitch Size** for a smaller DNG, click **Stitch** and trim irregular boundaries with **Crop** after stitching.
