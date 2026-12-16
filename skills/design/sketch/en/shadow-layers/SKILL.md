---
name: sketch-shadow-layers
title: "Drop shadows, inner shadows and spread"
description: "Separate offset, blur and spread and convert stacked shadows between inner and outer edges."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Shadows", "Inner Shadows", "Blur", "Spread"]
sources:
  - title: "Shadows"
    url: "https://www.sketch.com/docs/components-and-styles/styling/shadows/"
  - title: "Managing style properties"
    url: "https://www.sketch.com/docs/components-and-styles/styling/managing-style-properties/"
---

# Drop shadows, inner shadows and spread

In **Inspector → Style**, click **+** beside **Shadows** or **Inner Shadows**. Each row has its own color, blend mode and geometry.

- **X** and **Y** shift the shadow. Use X 0 and positive Y for a centered shadow below the layer. Negative Y reverses the vertical offset.

- **Blur** softens the edge. **Spread** expands or contracts the shadow on all sides. With blur zero, spread 4 adds 8 pixels to a drop shadow’s width.

![The same offset applied outside and inside a shape beside an expanded shadow](./assets/shadow-layers.svg)

- Add a second row to separate a short, tight shadow from a diffuse one. Disable each row in turn to isolate its contribution.

- Right-click the row for **Change to Inner Shadow** or **Change to Drop Shadow**. An inner shadow appears along the inside edge.

- On a group, shadows follow the child layers. To cast a continuous rectangle, apply the shadow to a rectangular background layer.
