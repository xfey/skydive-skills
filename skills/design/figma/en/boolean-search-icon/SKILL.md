---
name: figma-boolean-search-icon
title: "Boolean operations, Outline stroke and Flatten"
description: "Control how overlapping geometry combines and decide when to convert editable operands into vector paths."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Boolean operations, Subtract selection, Outline stroke, Flatten, SVG, vector editing]
sources:
  - title: "Boolean operations"
    url: "https://help.figma.com/hc/en-us/articles/360039957534-Boolean-operations"
  - title: "Convert strokes to vector paths"
    url: "https://help.figma.com/hc/en-us/articles/33052305733015-Convert-strokes-to-vector-paths"
  - title: "Flatten layers"
    url: "https://help.figma.com/hc/en-us/articles/30101373312279-Flatten-layers"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Boolean operations, Outline stroke and Flatten

A boolean group retains its source layers. Expand it in **Layers** to edit a contour or change the stacking order.

- **Boolean operations → Subtract selection** cuts the upper layers out of the bottom layer. Use **Option+Shift+S** (Windows **Alt+Shift+S**) or search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for **Subtract selection**.

- **Intersect selection** retains the common overlap. **Exclude selection** removes the overlap between two shapes and retains their outer regions.

![Subtracting concentric shapes leaves a wall half the diameter difference](./assets/subtract.svg)

- **Outline stroke** converts a stroke’s visible width, caps and joins to filled contours. Right-click the stroked layer or press **Option+Cmd+O** (Windows **Ctrl+Alt+O**) before combining it with filled geometry.

- **Union selection** combines the occupied areas. Select the outlines and shapes, then press **Option+Shift+U** (Windows **Alt+Shift+U**). The operands remain editable.

- **Flatten** converts the selected result to a vector layer. Keep an editable copy with **Cmd+D** (Windows **Ctrl+D**) before pressing **Option+Shift+F** (Windows **Alt+Shift+F**). One vector layer may contain several contours.

![An outlined open stroke joins a closed shape before flattening](./assets/union.svg)
