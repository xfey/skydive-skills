---
name: sketchup-layout-scaled-drawing
title: "LayOut scaled drawing groups"
description: "Draw native 2D geometry at real dimensions and control its footprint on the sheet."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Scaled Drawing", "Draw Mode", "Paper Space"]
sources:
  - title: "LayOut · Creating a Scaled Drawing"
    url: "https://help.sketchup.com/en/layout/creating-scaled-drawing"
  - title: "LayOut · Document Setup"
    url: "https://help.sketchup.com/en/layout/document-setup"
  - title: "LayOut · Perspective and Scale"
    url: "https://help.sketchup.com/en/layout/perspective-and-scale"
---

# LayOut scaled drawing groups

In LayOut open **Window → Scaled Drawing**. Set the drawing scale or select an orthographic SketchUp viewport first to use its scale for the drawing context.

- Choose **Enter Draw Mode** in versions with a paperless canvas. In earlier versions use **Make Scaled Drawing**. Draw lines and shapes using real-world dimensions in Measurements.

- At 1:20, a `2m` line occupies 100 mm on the page. At 1:50 the same line occupies 40 mm. The displayed drawing scale controls paper length without changing the represented distance.

![1:20  ·  2 m → 100 mm · 1:50  ·  2 m → 40 mm](./assets/controls.svg)

- Use **Hide** or **Fade** to control how much surrounding content remains visible. **Exit Draw Mode** or **Esc** returns the geometry to the page as a scaled group.

- For existing grouped LayOut linework, right-click → **Scale** and choose the desired ratio. Select the scaled group and use **Edit Drawing** to add more entities at that scale.

- Keep ordinary sheet text and border graphics outside the scaled group. To trace over a viewport, lock it on a separate layer. A SketchUp viewport has its own camera and scale controls under **SketchUp Model**.
