---
name: sketch-stack-spacing
title: "Stack direction, padding and spacing"
description: "Control Stack Layout flow, overlap and automatic gaps with paired or independent padding."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Stack Layout", "padding", "gap", "Space Between"]
sources:
  - title: "Stack Layout"
    url: "https://www.sketch.com/docs/designing/stack-layout/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Stack direction, padding and spacing

**Arrange → Stack → Add Stack Layout** (⌘L or ⇧S) turns a selection into a stack. On a frame use **Inspector → Layout → Add Stack Layout**.

- In **Inspector → Stack**, set **Direction** to horizontal for a row or vertical for a column. Align items across that direction with cross-axis alignment.

- **Spacing** sets the gap between neighbors. Negative values make items overlap. Drag one item over a sibling to swap positions. Under additional settings use **Include borders in layout** to account for center or outside borders.

![Outer padding and inner spacing in a horizontal stack](./assets/stack-spacing.svg)

- **Space Between** sets spacing to **Auto**. With three 40-point items in 200 points of inner width, the two gaps each take (200 − 120) ÷ 2 = 40.

- **Toggle individual padding** exposes four sides. In two-field mode, **Pair padding values** links both axes. Hover and drag a padding handle to change all linked sides.

- **Arrange → Stack → Remove Stack Layout** (⌥⌘L) keeps the frame and layers. Check overlapping items if the stack used **Last on Top**.
