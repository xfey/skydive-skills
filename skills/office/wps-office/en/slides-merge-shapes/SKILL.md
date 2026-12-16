---
name: wps-office-slides-merge-shapes
title: "Merge Shapes and subtraction order"
description: "Keep overlaps, cut holes or split a drawing into editable regions."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Presentation", "Union", "Intersect", "Subtract"]
sources:
  - title: "WPS Slides Merge Shapes Feature Guide"
    url: "https://help.wps.com/c/wps-slides-editing-collaboration/2104502306598408194-wps-slides-merge-shapes-feature-guide"
  - title: "PPT如何设置两个图形相交效果？"
    url: "https://help.wps.cn/c/slides-cjwt/2115351968943931393"
---

# Merge Shapes and subtraction order

Select two overlapping shapes in Presentation and choose `Drawing Tools > Merge Shapes`. On Windows use `Ctrl`-click in sequence when selection order matters.

1. **Union** keeps the outer silhouette with no internal seam. **Intersect** leaves only the area covered by both shapes.

2. **Subtract** cuts the later selection out of the first. Select the base before the cutter. Reverse the order for the opposite remainder.

![Union · Intersect · Subtract](./assets/slides-merge-shapes.svg)

3. **Fragment** produces separate regions including the overlap. Click away and select the individual pieces to recolor them.

4. Use `⌘Z` (`Ctrl+Z`) to restore original operands. Ordinary grouping preserves the constituent objects for independent editing.
