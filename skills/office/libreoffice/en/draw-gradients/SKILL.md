---
name: libreoffice-draw-gradients
title: "Gradient fills and transparency"
description: "Change gradient geometry and fade opacity separately from color."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Area", "Gradient", "Transparency"]
sources:
  - title: "Creating Gradient Fills"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/gradient.html"
  - title: "Area window"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05210000.html"
---

# Gradient fills and transparency

Select a closed object and open `Format > Area`. Choose a gradient fill as the starting point.

1. Use a linear gradient for a single direction, axial for a mirrored ramp or radial for a center-outward blend.

2. Set the angle for directional types or X and Y center offsets for centered types. Border reserves an initial band of solid color.

![Linear · Radial · Transparency](./assets/draw-gradients.svg)

3. Adjust endpoint colors and intensities. Save a named preset with **Add** to reuse the combination.

4. On the transparency tab choose uniform or gradient transparency. At 0% the fill is opaque, at 100% it is transparent.
