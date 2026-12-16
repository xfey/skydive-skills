---
name: blender-subdivision-holding-loops
title: "Hold a machined corner with subdivision support loops"
description: "Space quad loops around a rim to control the highlight radius without sharpening the whole shell."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Hold a machined corner with subdivision support loops

A box lid needs a tight lip and a softer shoulder. Both can share one subdivision level.

1. Start from a closed quad shell. In Object Mode use **Ctrl+A → Scale** (macOS and Windows) so equal offsets give equal widths.
2. In `Modifiers → Add Modifier` search **Subdivision Surface**. Choose **Catmull-Clark**, set viewport and render levels to **2** and enable display in Edit Mode.
3. In Edit Mode hover a side edge. Use **Ctrl+R** or **F3 → Loop Cut and Slide**. Click once, slide toward the lip and click again. Leave about **5%** of the side height.

![Corner cross-section · Wide spacing · Paired supports](./assets/setup-corner.svg)

4. Cut a second loop on the top just inside the rim. If the top is a single face, inset it with **I** to form a continuous border.
5. Select a support loop with **Option+click** (Windows **Alt+click**). Press **G G** to slide it away for a broader reflection. Adjust both sides for a round profile.
6. If the cut stops at a triangle or n-gon, redirect the quad strip onto the flat panel. Disable **Optimal Display** to inspect the evaluated grid around a pinch.

![Rim topology · Continuous quad strip · Pole on the flat](./assets/result-loops.svg)
