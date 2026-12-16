---
name: sketchup-solid-tools
title: "Solid Tools, manifold tests and cut order"
description: "Choose a Boolean operation by the pieces to retain and the fate of the cutter."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Solid Tools", "Outer Shell", "Union", "Subtract", "Trim", "Split"]
sources:
  - title: "SketchUp · Modeling Complex 3D Shapes with the Solid Tools"
    url: "https://help.sketchup.com/en/sketchup/modeling-complex-3d-shapes-solid-tools"
  - title: "SketchUp · Editing a Component with Solid Tools"
    url: "https://help.sketchup.com/en/sketchup/editing-component-solid-tools"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/en/sketchup/inspecting-entity"
---

# Solid Tools, manifold tests and cut order

Select each closed group or component → **Entity Info**. Look for **Solid Group** or **Solid Component** and a volume. Each edge of a manifold shell belongs to exactly two faces.

- Inspect hidden geometry for holes, loose edges, interior partitions and shells touching only along an edge. A container of nested groups is not itself a single solid shell.

- Select overlapping solids and right-click → **Outer Shell** to discard enclosed detail. **Tools → Solid Tools → Union** combines volumes and can retain internal cavities.

![Subtract  ·  B minus A · Split  ·  three regions](./assets/controls.svg)

- For **Subtract**, click cutter A first and target B second. The result is B minus A and A disappears. **Trim** cuts in the same order and keeps A for another operation.

- **Intersect** retains only shared volume. **Split** separates the common part and each remainder. For two simply overlapping solids this produces three selectable pieces.

- Classic Solid Tools can replace a component instance with a group. If the cut must propagate, edit the shared definition and perform the cut on solid contents there.
