---
name: pixelmator-pro-super-resolution
title: "Super Resolution and exact pixel sizing"
description: "Choose automatic enlargement or set target dimensions and a resampling method."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["ML Super Resolution", "Image Size", "Lanczos"]
sources:
  - title: "Automatically increase image resolution in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/pix1d6f0eac3/mac"
  - title: "Resize an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix1db05dd71/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Super Resolution and exact pixel sizing

1. Choose `Image > Super Resolution` (⌥⌘U) for automatic enlargement of the document. This is the machine-learning upscaler also known as ML Super Resolution.

2. For a fixed output use `Image > Image Size` (⌥⌘I) instead. Set units to pixels and enter the intended width or height.

3. Keep **Scale proportionally** on. At twice the width and height the result contains four times as many pixels. For print, pixels equal inches × pixels per inch.

![Nearest neighbor / Interpolated / Detail-aware](./assets/diagram.svg)

4. Select **Super Resolution** in the algorithm list and click OK. This reaches the requested size in one pass, avoiding a separate automatic enlargement.

5. **Lanczos** favors small details. **Bilinear** interpolates neighboring values. **Nearest Neighbor** copies a pixel and keeps pixel-art edges blocky at integer scales.

6. Inspect fine lines at `⌘1` before sharpening. Canvas Size (⌥⌘C) changes the available area around layers without resampling their detail.
