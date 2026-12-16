---
name: blender-boolean-panel-cutouts
title: "Boolean operands, solver selection and intersection cleanup"
description: "Choose Difference, Union or Intersect and control coincident boundaries before downstream beveling."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Boolean", "Difference", "Exact", "cutter", "cleanup"]
sources:
  - title: "Blender 4.5 · Boolean Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/booleans.html"
  - title: "Blender 4.5 · Bevel Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/bevel.html"
  - title: "CrossMind · Bilibili 课程笔记《7天入门Blender》 — Day 3 修改器"
    url: "https://github.com/1DoubleHelix/7day-blender-practice"
---

# Boolean operands, solver selection and intersection cleanup

Difference subtracts the operand from the modified mesh. Union combines volumes. Intersect keeps only their common volume.

- Apply scale to both meshes. In Edit Mode on each, select all and press **Shift+N** to recalculate outside. Run **F3 → Non Manifold** in vertex mode after deselecting to locate open rims.

- Add `Modifiers → Add Modifier → Boolean`. Choose **Object** for a single operand or **Collection** for a set. **Float** favors speed on clean intersections. **Exact** handles overlapping faces. **Manifold** favors closed manifold inputs.

- Set the cutter’s `Object Properties → Viewport Display → Display As` to **Wire**. Turn off its camera icon in the Outliner so the solid cutter stays out of the render.

![Intersection · Coplanar top · Crossing faces](./assets/setup-cut.svg)

- For **Difference**, cross the surface cleanly. A tangent boundary can leave a zero-width contact. Offset it before adjusting tolerances.

- For doubled vertices, edit the offending operand, select the seam and use **M → By Distance** with a threshold below the smallest intentional gap.

- Put **Bevel** below Boolean to include the intersection edges. If shading pinches, disable Bevel and inspect short segments at the intersection.

![Modifier order · Closed operands · Difference / Exact · Bevel / 0.5 mm](./assets/result-stack.svg)
