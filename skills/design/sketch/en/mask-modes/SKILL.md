---
name: sketch-mask-modes
title: "Outline and alpha mask boundaries"
description: "Control hard clipping, gradient fades and which siblings escape a mask."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Outline Mask", "Alpha Mask", "Ignore Underlying Mask", "gradient"]
sources:
  - title: "Masking shapes"
    url: "https://www.sketch.com/docs/designing/shapes/masking-shapes/"
  - title: "Gradients"
    url: "https://www.sketch.com/docs/components-and-styles/styling/gradients/"
---

# Outline and alpha mask boundaries

Select the shape and choose **Layer → Mask → Use as Mask** (⌃⌘M). In the resulting **Layer List**, masked content sits above its mask.

- For an image and a shape, draw the shape above the image, select both and choose **Layer → Mask → Mask Selection**. Sketch groups them and moves the mask below.

- **Outline Mask** uses the silhouette. A disabled visible fill still clips at the same boundary. Move the image inside the group to reframe it.

![An identical mask outline produces a hard crop or a continuous fade](./assets/mask-modes.svg)

- Select the mask and choose **Layer → Mask → Mask Mode → Alpha Mask**. Set a gradient fill with stop opacities of 100% and 0% for a fade.

- Two fully opaque stops reveal equally even if their colors differ. Move the transparent stop inward to finish the fade earlier.

- Group the mask with its targets to limit its scope. On a sibling above it choose **Layer → Mask → Ignore Underlying Mask** to exempt that layer.
