---
name: gimp-transform-3d
title: "3D Transform camera, depth and axes"
description: "Rotate a flat layer in perspective using a vanishing point and local axes."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["3D Transform", "Vanishing point", "Rotation center", "Projected plane", "Transform"]
sources:
  - title: "GIMP 3.0 — 3D Transform"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-transform-3d.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-transform.html"
---

# 3D Transform camera, depth and axes

The tool projects a flat plane. It does not model hidden faces or thickness.

`Tools > Transform Tools > 3D Transform` · **Shift+W**

1. Select a layer and place the vanishing point in the camera controls. Changing it shifts the apparent viewing direction.
2. Use position controls for X and Y offsets. Adjust depth along Z to change projected scale.
3. Rotate around X or Y for foreshortening and Z for rotation within the plane. Set the pivot before fine adjustments.

![Vanishing point · Rotation center · Projected plane](./assets/diagram.svg)

4. Use the local frame for movement relative to the tilted layer. Constrain an axis to isolate a single direction.
5. Compare the projected corners with the grid, set clipping to retain needed bounds and press **Enter**.
