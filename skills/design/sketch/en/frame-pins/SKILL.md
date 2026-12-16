---
name: sketch-frame-pins
title: "Edge pins and fixed or relative sizing"
description: "Anchor children, assign automatic pins and isolate position changes from width and height changes."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["pinning", "Auto Pin", "Fix Size", "relative sizing"]
sources:
  - title: "Frames"
    url: "https://www.sketch.com/docs/designing/frames/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Edge pins and fixed or relative sizing

Select a child in a plain frame. **Layer → Pin** controls edge attachment. The Inspector’s **Width** and **Height** menus below the size fields control dimensions.

- For the classic Fix Size behavior, leave the relevant axis **Fixed**. Choose **Relative** for an axis that should resize with the parent.

- Layers start pinned top-left. Position a fixed-width control 16 points from the right, clear the left pin, set the right pin and keep the top pin.

![Right pin preserves a 16-point inset as the frame widens](./assets/frame-pins.svg)

- Control-click the Inspector pin control for **Pin All** or **Pin None**. Apply **Layer → Pin → Auto Pin** (⇧A) to infer edges from the current position.

- On the frame, **Layer → Pin → Auto Pin Contents** (⌥⇧A) processes children together. Run it again after adding layers or moving them to another edge.

- Drag the frame edge to see how the child responds. Holding **⌘** during that drag bypasses resizing of the contents.
