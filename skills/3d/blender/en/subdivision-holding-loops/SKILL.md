---
name: blender-subdivision-holding-loops
title: "Subdivision Surface support loops, sliding and edge flow"
description: "Control Catmull-Clark curvature with local loop spacing and route poles away from sharp transitions."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Subdivision Surface", "hard surface", "edge flow", "Catmull-Clark"]
sources:
  - title: "Blender 4.5 · Subdivision Surface Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/subdivision_surface.html"
  - title: "Blender 4.5 · Loop Cut and Slide"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/edge/loopcut_slide.html"
  - title: "CrossMind · Bilibili 课程笔记《7天入门Blender》 — Day 3 修改器"
    url: "https://github.com/1DoubleHelix/7day-blender-practice"
---

# Subdivision Surface support loops, sliding and edge flow

Extra levels refine the same limit surface. Tighter support loops change its shape.

- Start from a closed quad shell. In Object Mode use **Ctrl+A → Scale** (macOS and Windows) so equal offsets give equal widths.

- In `Modifiers → Add Modifier` search **Subdivision Surface**. Choose **Catmull-Clark**, set viewport and render levels to **2** and enable display in Edit Mode.

- Hover an edge in Edit Mode. Use **Ctrl+R** or **F3 → Loop Cut and Slide**. Click to start sliding, click again to confirm or right-click to center.

![Corner cross-section · Wide spacing · Paired supports](./assets/setup-corner.svg)

- Add a support loop on each side of the transition. Use **I** to inset a face when the loop would terminate at an n-gon.

- Select a support loop with **Option+click** (Windows **Alt+click**). Press **G G** to slide it away for a broader reflection. Adjust both sides for a round profile.

- If the cut stops at a triangle or n-gon, redirect the quad strip onto a flat region. Disable **Optimal Display** to inspect the evaluated grid around a pinch.

![Rim topology · Continuous quad strip · Pole on the flat](./assets/result-loops.svg)
