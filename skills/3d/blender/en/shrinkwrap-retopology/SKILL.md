---
name: blender-shrinkwrap-retopology
title: "Retopologize a sculpt with snapping and Shrinkwrap"
description: "Lay quad rings over a sculpt and limit projection around lips, eyelids and thin surfaces."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Retopologize a sculpt with snapping and Shrinkwrap

Use snapping while extending the cage and a live modifier to keep relaxed vertices on the sculpt.

1. Place a quad near the cheek. Turn on **In Front** in its `Object Properties → Viewport Display`. For a symmetric head, add **Mirror** first with the origin on the midline.
2. In the viewport magnet popover set **Snap Target for Individual Elements → Face Project**. Under **Target Selection** turn off **Include Active** and keep **Include Non-Edited** on. Toggle snapping with **Shift+Tab**.
3. Extrude the boundary with **E** from a view facing the surface. Follow the eyelid in a closed loop, then bridge toward the cheek. Keep poles out of the fold.

![Eyelid topology · Concentric loops · Flow into the cheek](./assets/setup-rings.svg)

4. Add **Shrinkwrap** after Mirror, target the sculpt and select **Nearest Surface Point → Above Surface**. Try **Offset 0.001 m** on a life-size head.
5. If vertices jump across a lip, isolate that patch with a vertex group. Exclude it from the nearest pass using the inverted group. Add a second Shrinkwrap restricted to the original group.
6. On that pass use **Project** along the local axis pointing into the sculpt. Enable only the matching direction and keep the projection limit shorter than the distance to the far wall.

![Thin surfaces · Nearest can jump · One direction + limit](./assets/result-project.svg)
