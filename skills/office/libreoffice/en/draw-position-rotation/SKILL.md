---
name: libreoffice-draw-position-rotation
title: "Position, resize anchors and rotation"
description: "Set exact object coordinates and move the pivot for angled transforms."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Position and Size", "Rotation", "Pivot"]
sources:
  - title: "Position and Size"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05230000.html"
  - title: "Rotating Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/rotate_object.html"
---

# Position, resize anchors and rotation

Select an object and open `Format > Position and Size` (`F4`) to edit its geometry numerically.

1. Choose a reference point before entering X and Y. A corner places that corner at the coordinates, while the center references the object midpoint.

2. Set width and height, maintaining the ratio for proportional resizing. The size base point stays fixed as the opposite side moves.

![Position · Size · Rotation](./assets/draw-position-rotation.svg)

3. Use `Shape > Rotate` and drag the pivot circle away from the center to change the axis. Drag a corner handle to rotate.

4. Hold `Shift` for 15° increments. For an exact angle enter the rotation and pivot coordinates in the rotation tab.
