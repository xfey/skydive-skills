---
name: pixelmator-pro-levels-curves
title: "Levels endpoints and Curves control points"
description: "Remap shadows, quarter-tones and highlights while controlling channel contrast."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Levels", "Curves", "Luminance"]
sources:
  - title: "Adjust tonal levels in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixd88337f00/mac"
  - title: "Adjust tonal curves in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-za/guide/pixelmator-pro/pix0accab39b/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Levels endpoints and Curves control points

1. Press `A`, then `⌘L` for **Levels**. Choose RGB for combined channels, Luminance for brightness without saturation changes or an individual channel for a cast.

2. Move black right and white left toward the first significant histogram data. Values beyond them collapse to black or white. Avoid cutting into detail-bearing peaks.

3. Drag the middle handle left to brighten midtones or right to darken them. Quarter-tone handles shape the two intervals without moving the principal points.

![Linear / Increase contrast / Lift shadows](./assets/diagram.svg)

4. Open **Curves** with `⌘K`. Input runs left to right from dark to light. Click to add a point, drag up to brighten, down to darken or off the graph to delete.

5. Lower a shadow point and raise a highlight point to steepen the middle of an S-curve. Reverse both moves to compress contrast. Add an anchor to protect a nearby tone.

6. On Red, Green or Blue, raising a point adds that color, lowering it favors cyan, magenta or yellow respectively. The gray eyedropper neutralizes the sampled area across channels.
