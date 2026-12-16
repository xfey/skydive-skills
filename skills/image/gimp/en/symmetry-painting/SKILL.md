---
name: gimp-symmetry-painting
title: "Mirror, Mandala and Tiling symmetry"
description: "Reflect, rotate or repeat live brush strokes around image-specific axes."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Symmetry Painting", "Mirror", "Mandala", "Tiling", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Symmetry Painting Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-symmetry-dialog.html"
  - title: "GIMP 3.0 — Paintbrush"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-paintbrush.html"
---

# Mirror, Mandala and Tiling symmetry

Symmetry generates additional marks as you paint. Existing pixels do not follow later axis changes.

`Windows > Dockable Dialogs > Symmetry Painting`

1. Select a paint tool. In **Mirror**, enable horizontal or vertical symmetry and drag the corresponding axis into position.
2. For central symmetry compare the diagonally opposite impression. Disable brush transformation to preserve the orientation of an asymmetric tip.
3. In **Mandala** place the center and choose the number of strokes. With six copies around a full turn the angular spacing is **60°**.

![Mirror · Mandala · Tiling](./assets/diagram.svg)

4. Choose **Tiling** for translation. Set X and Y intervals, row shift and repeat limits. Zero maximum allows repeats across the image.
5. Test a short stroke near the boundary on a separate layer. Return symmetry to None before ordinary painting.
