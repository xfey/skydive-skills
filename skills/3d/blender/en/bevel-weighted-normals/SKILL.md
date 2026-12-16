---
name: blender-bevel-weighted-normals
title: "Bevel limits, face strength and Weighted Normal order"
description: "Limit edge rounding by angle and bias smooth shading toward the original adjacent faces."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# Bevel limits, face strength and Weighted Normal order

Bevel changes geometry. Weighted Normal reads the resulting face corners and adjusts shading without moving vertices.

- Apply **Ctrl+A → Scale** in Object Mode. Run **F3 → Shade Smooth**. Put any Boolean cuts ahead of the finishing modifiers.

- In `Modifiers → Add Modifier → Bevel` choose **Edges → Limit Method → Angle**. At **30°** only sharper transitions qualify. Try **Amount 2 mm**, **Segments 3** and **Clamp Overlap**.

- In **Bevel → Shading**, set **Face Strength → Affected**. The adjacent original faces become strong and the new bevel faces carry lower strengths.

![Modifier evaluation · Boolean / cut · Bevel / 2 mm × 3 · Weighted Normal / last](./assets/setup-stack.svg)

- Add **Weighted Normal** below Bevel. Choose **Face Area**, **Weight 50** and enable **Face Influence** to read the strengths.

- Enable **Keep Sharp** to preserve normal splits. Raising Weight above **50** increases the influence of larger faces in Face Area mode.

- If the bevel shrinks everywhere near a tight cut, inspect short edges around that cut. Move the cutter or reduce Amount until the local gap fits both bevels.

![Shading across the bevel · Averaged normals · Strong adjacent face](./assets/result-normals.svg)
