---
name: blender-proportional-editing
title: "Proportional Editing radius, falloff and connectivity"
description: "Change how distance and mesh connectivity distribute a transform across unselected elements."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Proportional Editing", "Connected Only", "Falloff", "Projected from View"]
sources:
  - title: "Blender 4.5 · Proportional Editing"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/controls/proportional_editing.html"
---

# Proportional Editing radius, falloff and connectivity

Object Mode moves whole nearby objects. Edit Mode changes nearby mesh elements, with selected elements receiving the full transform.

- Use **O** in the 3D Viewport or the concentric circles in its header. Start **G**, **R** or **S**, then scroll to change radius. **PageUp / PageDown** also adjust it.

- Use **Shift+O** or the falloff menu. With normalized distance `d = distance / radius` inside the circle, **Linear** gives weight `1 − d` and **Sharp** gives `(1 − d)²`.

- **Smooth** eases at both ends. **Sphere** retains more influence near the edge. **Root** uses the square root of linear weight. **Constant** applies full influence. **Random** varies it per element.

![Weight over normalized distance](./assets/controls.svg)

- In mesh Edit Mode toggle **Connected Only** with **Option+O** (Windows **Alt+O**) to measure distance along connected geometry. Separate islands receive no influence.

- For **Projected from View** disable Connected Only. View depth then drops out of the distance test, so hidden vertices directly behind the selection can move too.
