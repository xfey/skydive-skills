---
name: sketch-grid-layout
title: "Square grids and column layouts"
description: "Set grid intervals, compute column spans and switch snapping references on top-level frames."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Grid Settings", "Layout Settings", "gutter", "snapping"]
sources:
  - title: "The Canvas"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-canvas/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Square grids and column layouts

**View → Canvas → Grid Settings** (⌃⌘G) controls a square grid. **Layout Settings…** (⌃⌘L) in the same menu controls columns and rows.

- Select one or more top-level frames to edit their grids together. With no frames on the Canvas, settings apply directly to the Canvas.

- In **Grid Settings**, set the cell size, heavy line interval and colors. An 8-point cell with a heavy line every four cells marks 32-point units. Toggle with **⌃G**.

![Four 72-point columns separated by three 16-point gutters](./assets/grid-layout.svg)

- In **Layout Settings…**, set the column count, width and gutter. Four columns of 72 with three gutters of 16 occupy 336 points. A two-column span is 160.

- Use **⌃L** to toggle the layout grid independently. With layout snapping active, layers follow the grid and ignore Smart Guides.

- Hold **⌃** while moving to bypass snapping for a single drag. Hold **Space** at rest to hide guides, grids and selection handles temporarily.
