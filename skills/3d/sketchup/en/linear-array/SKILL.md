---
name: sketchup-linear-array
title: "Linear copies by pitch or overall span"
description: "Multiply one displacement or subdivide a fixed end-to-end distance with Move."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Move", "Copy", "Linear Array", "Measurements"]
sources:
  - title: "SketchUp · Moving Entities Around"
    url: "https://help.sketchup.com/en/sketchup/moving-entities-around"
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/en/using-measurements-box"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# Linear copies by pitch or overall span

Preselect the geometry, choose **Tools → Move** (`M`) and tap **⌥** (Windows **Ctrl**) until the plus cursor appears. Click the base point and establish a direction.

- Place the first copy by clicking or entering a pitch such as `600mm` and pressing Return. Keep Move active and type the array expression directly into **Measurements**.

- **External** array — enter `*4` or `x4` (also `4x`). Four copies include the first copy. With the original there are five positions at 0, 600, 1200, 1800 and 2400 mm.

![×4  ·  repeat one pitch · /4  ·  split one span](./assets/controls.svg)

- **Internal** array — place the first copy at the far end, e.g. `2400mm`. Enter `/4` (also `4/`) for four intervals. Three new copies fill the gap at 600 mm pitch.

- Retype the multiplier or divisor before another operation to adjust the result. For **N** positions including both ends, divide by **N − 1**.

- Use a component when subsequent geometry edits should propagate. Copies of loose touching edges can merge immediately in the same context.
