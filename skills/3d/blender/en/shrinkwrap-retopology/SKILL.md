---
name: blender-shrinkwrap-retopology
title: "Face Project snapping and Shrinkwrap projection limits"
description: "Select snap targets and constrain nearest-point or directional projection on closely spaced surfaces."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["retopology", "Shrinkwrap", "Face Project", "Mirror"]
sources:
  - title: "Blender 4.5 · Shrinkwrap Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/shrinkwrap.html"
  - title: "Blender 4.5 · Snapping"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/controls/snapping.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# Face Project snapping and Shrinkwrap projection limits

Use snapping while extending the cage and a live modifier to keep relaxed vertices on the sculpt.

- On the editable mesh enable **Object Properties → Viewport Display → In Front**. If needed add **Mirror** with its origin on the symmetry plane.

- In the viewport magnet popover set **Snap Target for Individual Elements → Face Project**. Under **Target Selection** turn off **Include Active** and keep **Include Non-Edited** on. Toggle snapping with **Shift+Tab**.

- In Edit Mode extrude with **E** from a view facing the target. Each new vertex projects independently along the view direction.

![Boundary topology · Concentric loops · Outer edge flow](./assets/setup-rings.svg)

- Add **Shrinkwrap** after Mirror and choose the target. **Nearest Surface Point → Above Surface** uses the target normals for the offset.

- For thin gaps assign problem vertices to a group. Use the inverted group on the nearest pass and the original group on a second Shrinkwrap.

- On that pass use **Project** along the local axis pointing into the sculpt. Enable only the matching direction and keep the projection limit shorter than the distance to the far wall.

![Thin surfaces · Nearest can jump · One direction + limit](./assets/result-project.svg)
