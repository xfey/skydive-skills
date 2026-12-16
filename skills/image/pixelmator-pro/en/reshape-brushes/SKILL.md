---
name: pixelmator-pro-reshape-brushes
title: "Reshape brushes for local liquify edits"
description: "Push, inflate, contract or twist pixels with local brush controls."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Reshape", "Distort", "Bump", "Pinch", "Twirl"]
sources:
  - title: "Reshape areas of an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixab55580d5/mac"
  - title: "Warp a layer in Pixelmator Pro for Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/md49514rvgv2/mac"
---

# Reshape brushes for local liquify edits

1. Open `Tools > Reshape` or hold the grouped tool in the sidebar. Set **Brush Size** for the area moved and **Strength** for displacement per pass.

2. **Distort** pushes and pulls pixels along the drag. This is the directional warp brush. Start on the contour and make short strokes across it.

3. **Bump** moves pixels outward from the brush center. Center the brush on the feature to expand both sides evenly.

![Push / Bump and pinch / Twirl](./assets/diagram.svg)

4. **Pinch** pulls pixels inward. Keep the footprint off nearby straight lines or they will bow toward the center too.

5. For **Twirl** choose **Twirl Right** or **Twirl Left** before dragging. Reduce Strength for smaller angular changes and use Reset to discard the current adjustment.

6. For a bend spanning an entire layer, `Edit > Warp` uses a grid with handles and requires Apple Creator Studio. The four local brushes operate directly along strokes.
