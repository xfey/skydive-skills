---
name: gimp-grid-guides
title: "Grid spacing, guides and snapping"
description: "Combine regular intervals with one-off alignment lines and independent snap targets."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Configure Grid", "Snap to Grid", "Guides", "Spacing", "Workspace"]
sources:
  - title: "GIMP 3.0 — Configure Grid…"
    url: "https://docs.gimp.org/3.0/en/gimp-image-configure-grid.html"
  - title: "GIMP 3.0 — New Guide (by Percent)"
    url: "https://docs.gimp.org/3.0/en/script-fu-guide-new-percent.html"
  - title: "GIMP 3.0 — Snap to Grid"
    url: "https://docs.gimp.org/3.0/en/gimp-view-snap-to-grid.html"
---

# Grid spacing, guides and snapping

Grid settings belong to the image. Visibility and magnetic snapping have separate switches.

`Image > Configure Grid`

1. Unlink horizontal and vertical spacing for rectangular cells. Offset translates the grid origin without moving pixels.
2. Enable `View > Show Grid` and `View > Snap to Grid` separately. Toggle snapping off for small free adjustments.
3. Drag from a ruler for an absolute guide or choose `Image > Guides > New Guide (by Percent)` and enter **50** for a center line.

![Spacing · 50% guide · Snap edge](./assets/diagram.svg)

4. Use `View > Snap to Guides`. If a different edge wins, disable competing canvas or bounding-box snaps in the same menu.
5. With **M**, pick the guide and drag it back onto a ruler to remove it. Guides and the display grid stay out of normal raster exports.
