---
name: final-cut-pro-auto-mask
title: "Auto Mask types and boundary controls"
description: "Select a recognized region or facial feature and refine its boundary."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "12.3+"
category: video
lang: en
os: [macos]
tags: ["Auto Mask", "smart mask", "facial features"]
sources:
  - title: "Apple · Use the Auto Mask"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-auto-mask-ver6c261d07c/mac"
  - title: "Apple · Add an Auto Mask to a video effect"
    url: "https://support.apple.com/guide/final-cut-pro/add-an-auto-mask-to-a-video-effect-ver722466c60/mac"
  - title: "Apple · Use Auto Mask or Magnetic Mask"
    url: "https://support.apple.com/guide/final-cut-pro/use-auto-mask-or-magnetic-mask-ver574fc632c/mac"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Auto Mask types and boundary controls

From version 12.3, type selection drives the mask. Use Magnetic Mask for a hand-guided outline.

1. Select a clip and choose `Modify > Add Auto Mask` (**⌃⌘K**). To restrict a single effect instead, use its `Add Smart Mask > Auto Mask` menu in the Video inspector.

2. Move over a detected object or feature in the viewer and click. Change `Type` in the inspector to select a different category.

![Position versus softness · Shrink / Expand / Blur](./assets/diagram.svg)

3. Use `Shrink/Expand` to move the boundary inward or outward. Adjust `Erode` to bias feathering without relocating the edge.

4. Use `Blur` for a softer transition. For overlapping masks set distinct highlight colors to identify each region.

![Same matte with a hard edge at left and a feathered edge at right](./assets/comparison.png)
