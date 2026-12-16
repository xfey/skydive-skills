---
name: sketch-fill-stack
title: "Multiple fills and gradient stops"
description: "Layer translucent gradients over image fills and position stops with keyboard increments."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["fills", "gradient", "image fill", "opacity"]
sources:
  - title: "Fills"
    url: "https://www.sketch.com/docs/components-and-styles/styling/fills/"
  - title: "Gradients"
    url: "https://www.sketch.com/docs/components-and-styles/styling/gradients/"
  - title: "Managing style properties"
    url: "https://www.sketch.com/docs/components-and-styles/styling/managing-style-properties/"
---

# Multiple fills and gradient stops

Click **Inspector → Fills → +** for each fill. Drag the blank part of a row to change paint order. An opaque top fill hides the ones beneath.

- Click the lower swatch → **Image fill → Choose Image** or drag a file onto its preview. **Stretch** changes proportions and **Tile** repeats the image.

- For the upper fill choose **Linear**, **Radial** or **Angular**. Reduce this row’s opacity to reveal the image. Layer opacity affects the composite.

![An image under a gradient whose three stops have different opacity](./assets/fill-stack.svg)

- Click the canvas gradient line to add a stop. Select it in the Color panel to edit color and opacity. Hex **#FF000080** is red at about 50% opacity.

- Use **Tab** between stops, **←/→** for 1% and **⇧←/→** for 10%. Press **=** to center an interior stop between neighbors.

- Toggle a row to compare fills. Control-click → **Remove** deletes it. **⇧X** swaps fills and borders, making translucent gradient fills opaque as borders.
