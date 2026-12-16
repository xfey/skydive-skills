---
name: blender-solidify-thickness
title: "Solidify offset, rim fill and thickness limits"
description: "Place a shell relative to its source and manage corners, boundaries and non-manifold intersections."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Solidify", "Thickness", "Offset", "Normals"]
sources:
  - title: "Blender 4.5 · Solidify Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/solidify.html"
  - title: "Blender 4.5 · Editing Normals"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/mesh/normals.html"
---

# Solidify offset, rim fill and thickness limits

Thickness follows local normals. Nonuniform object scale stretches the result differently along each axis.

- Use **Ctrl+A → Scale** in Object Mode. In Edit Mode select faces and use **Shift+N** to recalculate outside. For open surfaces use **Option+N** (Windows **Alt+N**) to flip inconsistent normals.

- Choose **Modifiers → Add Modifier → Solidify**. For positive **Thickness**, **Offset −1** extends inward, **0** splits thickness equally, **+1** extends outward.

- Enable **Rim → Fill** to join the shells along open edges. **Only Rim** retains the connecting walls without adding the parallel surface.

![Positive thickness relative to the source](./assets/controls.svg)

- Use **Simple → Even Thickness** to compensate at corners. **Complex** handles more difficult junctions at a higher evaluation cost.

- Clamp reduces local thickness near short edges but cannot guarantee clearance across a narrow gap. Put **Subdivision Surface** first for a smooth source or last to round the new rims.
