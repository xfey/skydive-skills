---
name: final-cut-pro-color-shape-masks
title: "Intersect Color and Shape Masks"
description: "Restrict a sampled color to a spatial region inside one correction."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Color Mask", "Shape Mask", "Intersect"]
sources:
  - title: "Apple · Add a color mask"
    url: "https://support.apple.com/guide/final-cut-pro/add-a-color-mask-ver40b008a7/mac"
  - title: "Apple · Edit a color mask"
    url: "https://support.apple.com/guide/final-cut-pro/edit-a-color-mask-vera699eacc8/mac"
  - title: "Apple · Add shape masks to a color mask"
    url: "https://support.apple.com/guide/final-cut-pro/add-shape-masks-to-a-color-mask-verfc8a54d6/mac"
---

# Intersect Color and Shape Masks

The color mask qualifies pixels by color. The shape rejects similar colors elsewhere in the frame.

1. Add a correction with **⌘6**. In its mask menu choose `Add Color Mask`. Drag the eyedropper across a narrow color sample in the viewer.

2. **⇧-drag** to add shades and **⌥-drag** to subtract spill. Choose `Black and White` from the View Masks menu, then click `View Masks` to inspect the matte.

![Only overlapping pixels survive · Color Mask / Shape Mask / Intersect](./assets/diagram.svg)

3. Add a Shape Mask to the same correction. In the mask list keep the shape above on Add and the color mask on Intersect.

4. Move the center and resize the shape. Adjust the gap between outlines for feathering. White is selected, black excluded and gray partially selected.

5. Turn off mask viewing and grade the inside. For a moving boundary animate the shape controls separately from the color correction.
