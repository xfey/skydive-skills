---
name: blender-pivot-transform-orientation
title: "Transform pivot points and custom orientations"
description: "Set a rotation center independently from the axis and reuse a face normal as a transform orientation."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Pivot Point", "Transform Orientation", "3D Cursor", "Local"]
sources:
  - title: "Blender 4.5 · Transform Orientation"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/controls/orientation.html"
  - title: "Blender 4.5 · Transform Pivot Point"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/controls/pivot_point/index.html"
  - title: "Blender 4.5 · Individual Origins"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/controls/pivot_point/individual_origins.html"
---

# Transform pivot points and custom orientations

The pivot fixes the center for rotation and scale. Orientation supplies the axes for numeric constraints and the gizmo.

- In the 3D Viewport press **.** for **Transform Pivot Point** and **,** for **Transform Orientation**. Both menus are in the header. Use the main keyboard punctuation keys.

- **Median Point** averages selected positions. **Active Element** anchors the last active item. **Individual Origins** rotates separate objects or disconnected face regions around their own centers.

- For an external center select a reference and use **Shift+S → Cursor to Selected**. Change the selection and set the pivot to **3D Cursor** before rotating.

![Rotation centers](./assets/controls.svg)

- In **Global** orientation type **G X X 2** for two units along local X. From another orientation repeating the axis switches to global X.

- In Edit Mode select one face and use **Orientation → +** or **F3 → Create Orientation**. Select that orientation, then **G Z** moves along the saved normal even after changing selection.
