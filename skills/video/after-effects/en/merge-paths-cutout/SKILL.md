---
name: after-effects-merge-paths-cutout
title: "Merge Paths modes and shape operator order"
description: "Combine live paths with Add, Subtract, Intersect or Exclude Intersections before applying fills and strokes."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Merge Paths", "Subtract", "boolean", "shape group"]
sources:
  - title: "Paint and path operations, Shape attributes for shape layers"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# Merge Paths modes and shape operator order

Merge Paths combines the paths above it within the same shape group. Their stacking order matters for subtraction.

1. In `Layer > New > Shape Layer`, use **Contents > Add > Group**. Add two or more closed paths at the same level within the group.

2. Choose **Add > Merge Paths**. Keep the operator below the input paths and a shared **Fill** or **Stroke** below the operator. Remove individual styles that obscure the result.

![Top path minus lower path · Two paths · Subtract · Offset lower path](./assets/diagram.svg)

3. **Merge** produces a compound path. **Add** retains the union. **Intersect** retains only the common area. **Exclude Intersections** removes the overlap between two paths.

4. **Subtract** removes the lower paths from the topmost path. Drag a path above or below another in the Timeline to reverse which area is cut away.

5. Animate an individual path’s **Position** or **Path** to change the intersection. Use **Transform** on the enclosing group to move the entire computed outline.
