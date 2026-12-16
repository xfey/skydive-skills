---
name: pixelmator-pro-boolean-components
title: "Boolean operations and live shape components"
description: "Combine vectors by overlap and stacking order while keeping their source shapes accessible."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Unite", "Subtract", "Intersect", "Exclude"]
sources:
  - title: "Combine shapes in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pixfd33bcf51/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Boolean operations and live shape components

1. Select two or more shape layers and Control-click a selected row in Layers. The uppermost shape is the cutter for subtraction.

2. **Unite Shapes** keeps the combined footprint. To unite while drawing with a shape tool, hold ⇧ before dragging the new shape.

3. **Subtract Shapes** removes the area of the lower shape covered by the top one. Hold ⌥ while drawing to subtract. Swap layer order for the opposite remainder.

![Unite / Subtract top / Intersect · Exclude](./assets/diagram.svg)

4. **Intersect Shapes** keeps the overlap (⇧⌥ while drawing). **Exclude Shapes** removes the overlap and keeps both outside lobes.

5. With more than two shapes, the lower components combine before the top shape is subtracted, intersected or excluded. Expand the disclosure arrow to edit components and update the result.

6. Control-click the combined layer and choose **Merge Shape Components** only when component-level edits are finished. This collapses the source sublayers.
