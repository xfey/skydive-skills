---
name: blender-boolean-panel-cutouts
title: "Editable Boolean recesses without sliver faces"
description: "Keep a live cutter, repair the operands and bevel the cut rim without collapsing the modifier stack."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Editable Boolean recesses without sliver faces

Use a closed cutter for a blind recess. Its top must clear the panel and its bottom sets the depth.

1. Apply scale to both meshes. In Edit Mode on each, select all and press **Shift+N** to recalculate outside. Run **F3 → Non Manifold** in vertex mode after deselecting to locate open rims.
2. On the panel add `Modifiers → Boolean`. Set **Difference**, **Object** and pick the cutter. Choose **Exact** for overlapping geometry.
3. Set the cutter’s `Object Properties → Viewport Display → Display As` to **Wire**. Turn off its camera icon in the Outliner so the solid cutter stays out of the render.

![Recess section · Coplanar top · Cutter crosses the skin](./assets/setup-cut.svg)

4. Move a tangent cutter wall clear of existing edges. For a through-hole, extend both ends past the shell instead of stopping flush.
5. For doubled vertices, edit the offending operand, select the seam and use **M → By Distance** with a threshold below the smallest intentional gap.
6. Place **Bevel** after Boolean, starting at **0.5 mm** on a 10 cm part. If a corner pinches, disable Bevel temporarily to find the short intersection edge and reposition the cutter.

![Live panel · Closed operands · Difference / Exact · Bevel / 0.5 mm](./assets/result-stack.svg)
