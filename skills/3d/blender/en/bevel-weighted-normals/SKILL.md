---
name: blender-bevel-weighted-normals
title: "Flat panels with Bevel and Weighted Normal"
description: "Build a small three-segment bevel and bias the shading toward broad faces on a hard-surface enclosure."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Bevel", "Weighted Normal", "face strength", "hard surface"]
sources:
  - title: "Blender 4.5 · Bevel Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/bevel.html"
  - title: "Blender 4.5 · Weighted Normal Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/normals/weighted_normal.html"
  - title: "CrossMind · Bilibili 课程笔记《7天入门Blender》 — Day 3 修改器"
    url: "https://github.com/1DoubleHelix/7day-blender-practice"
---

# Flat panels with Bevel and Weighted Normal

For a 20 cm enclosure, start with a 2 mm highlight strip. Keep the panel planar in the base mesh.

1. Apply **Ctrl+A → Scale** in Object Mode. Run **F3 → Shade Smooth**. Put any Boolean cuts ahead of the finishing modifiers.
2. Search `Add Modifier → Bevel`. Set **Edges**, **Limit Method → Angle**, **30°**, **Amount 0.002 m**, **Segments 3**. Keep **Clamp Overlap** enabled.
3. In **Bevel → Shading**, set **Face Strength → Affected**. The adjacent original faces become strong and the new bevel faces carry lower strengths.

![Modifier evaluation · Boolean / slot · Bevel / 2 mm × 3 · Weighted Normal / last](./assets/setup-stack.svg)

4. Add **Weighted Normal** below Bevel. Choose **Face Area**, **Weight 50** and enable **Face Influence** to read the strengths.
5. Enable **Keep Sharp** if a deliberate sharp seam must survive. Sweep an Area light across the face and toggle just Weighted Normal to compare the highlight.
6. If the bevel shrinks everywhere near a tight cut, inspect short edges around that cut. Move the cutter or reduce Amount until the local gap fits both bevels.

![Shading across the bevel · Averaged normals · Strong panel face](./assets/result-normals.svg)
