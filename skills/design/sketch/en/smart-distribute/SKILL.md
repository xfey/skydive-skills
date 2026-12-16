---
name: sketch-smart-distribute
title: "Tidy spacing and Smart Distribute handles"
description: "Regularize uneven selections, adjust gaps and swap grid positions without rebuilding rows."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Smart Distribute", "Tidy", "Make Grid", "reorder"]
sources:
  - title: "Aligning layers"
    url: "https://www.sketch.com/docs/designing/layer-basics/aligning-layers/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Tidy spacing and Smart Distribute handles

Select loose layers and hover **Inspector → Design → Tidy** to preview rows and columns. Click to distribute them within the selection bounds.

- For a rough row or column, enter horizontal or vertical spacing beside **Tidy** directly. A single axis can be regularized without making a grid.

- Select at least two evenly spaced layers. Drag the **Smart Distribute** handle between them to adjust spacing. In a grid use separate row and column gaps.

![Gap handles resize spaces while circular handles reorder layers](./assets/smart-distribute.svg)

- Drag the circular handle at a layer’s center to reorder a row. In a selected grid drag it over another layer to swap slots without changing the row count.

- Missing handles usually mean unequal gaps or too little screen space. Apply **Tidy**, then zoom to the selection with **⌘2**.

- To generate additional cells from one layer, use **Arrange → Make Grid**. Drag the bottom-right handle for the row and column count, then adjust spacing.
