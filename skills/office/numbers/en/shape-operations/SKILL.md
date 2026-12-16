---
name: numbers-shape-operations
title: "Shape combinations and editable paths"
description: "Cut out overlaps, break apart vector components and edit individual points."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Make Editable", "Unite", "Subtract", "Break Apart"]
sources:
  - title: "Add and edit a shape in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-and-edit-a-shape-tan1a3d942c9/mac"
  - title: "Combine or break apart shapes in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan19969c3e5/mac"
  - title: "Layer, group, and lock objects in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan7fb86b731/mac"
---

# Shape combinations and editable paths

Cut out overlaps, break apart vector components and edit individual points.

1. Click **Shape** in the toolbar and insert two shapes. Move them until they overlap and ⇧-click both. Open the **Arrange** tab in the Format sidebar.

2. At the bottom choose **Unite** to keep the whole silhouette or **Intersect** to keep only the common area. **Exclude** removes the overlap but retains both outer portions.

3. **Subtract** uses the top shape to cut the lower one. Change stacking order with **Front** or **Back** before combining to reverse which area is cut.

![Unite → A ∪ B → Both shapes · Intersect → A ∩ B → Overlap · Subtract → A − B → Top cuts base](./assets/diagram.svg)

4. For a shape with distinct parts or an SVG, choose `Format > Shapes and Lines > Break Apart` when available. Ungroup the result if its components still move together.

5. Select a shape and choose `Format > Shapes and Lines > Make Editable`. Drag a point to change its contour. Duplicate with ⌘D before editing to keep the original geometry.
