---
name: sketch-scale-outlines
title: "Scale, resize and outline strokes"
description: "Scale borders, corners and shadows with geometry or turn a stroke into an editable filled path."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Scale", "Outline Stroke", "Convert to Outlines", "radius", "resize"]
sources:
  - title: "Scaling layers"
    url: "https://www.sketch.com/docs/designing/layer-basics/scaling-layers/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Scale, resize and outline strokes

**Layer → Transform → Scale** uses **K** in current Sketch. If older instructions say ⌘K, that shortcut now opens the Command Bar by default.

- Change width and height in the Inspector for ordinary resizing. Even a proportional resize normally leaves border thickness, corner radius and shadow sizes unchanged.

- In **Inspector → Layout · Scale** choose a corner, side or center as the stationary point. Change the scale to preview the result on the Canvas.

![Doubling width with resize keeps a 2-point border while Scale doubles it](./assets/scale-outlines.svg)

- At 200%, a 2-point stroke becomes 4, radius 8 becomes 16 and shadow blur 6 becomes 12. Scale from a side to keep that edge aligned.

- Hold **⌃** during scaling to bypass snapping. Finish with **Done** or **Return**.

- For Outline Stroke, leave point editing, select the bordered shape and use **Layer → Convert to Outlines** (⌥⌘O). This creates editable filled geometry. By default, **⇧⌘O** opens a local document.
