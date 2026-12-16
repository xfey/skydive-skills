---
name: figma-pixel-distribution
title: "Distribute horizontal spacing and pixel snapping"
description: "Calculate fractional gaps, control pixel snapping and preserve outer bounds during distribution."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [snap to pixel grid, distribute spacing, fractional pixels, alignment]
sources:
  - title: "Adjust alignment, rotation, position, and dimensions"
    url: "https://help.figma.com/hc/en-us/articles/360039956914-Adjust-alignment-rotation-position-and-dimensions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
  - title: "用了两年figma，总结的这几个小技巧让我的效率提升一大截！ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5572215.html"
---

# Distribute horizontal spacing and pixel snapping

**Distribute horizontal spacing** keeps the outermost edges fixed. Gap equals the free width divided by the number of intervals.

- Select at least three layers in a regular frame. Subtract their combined widths from the total selection width, then divide by **layer count − 1**.

- **Main menu → Preferences → Snap to pixel grid** controls whole-pixel snapping across design files. Disable it for exact fractional spacing.

- Search Quick Actions **Cmd+K** (Windows **Ctrl+K**) for **Distribute horizontal spacing**. If the free width is 23 px and there are two intervals, each gap is 11.5 px.

![An extra pixel in the row changes two 11.5 px gaps to 12 px each](./assets/pixel-distribution.svg)

- Zoom in and use **Shift+'** to display the pixel grid. Grid visibility and snapping are independent settings.

- For equal integer gaps, move the outermost edge until the remainder divides evenly and redistribute. With fixed bounds, allow adjacent gaps to differ by 1 px.
