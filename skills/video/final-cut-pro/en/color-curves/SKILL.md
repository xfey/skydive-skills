---
name: final-cut-pro-color-curves
title: "Color Curves for luma contrast and channel bias"
description: "Anchor tonal ranges and adjust individual RGB channels."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Color Curves", "Luma", "Preserve Luma"]
sources:
  - title: "Apple · Use the Color Curves effect"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-color-curves-effect-verf87ca7b62/mac"
  - title: "Apple · Display video scopes"
    url: "https://support.apple.com/guide/final-cut-pro/display-video-scopes-ver761cad58/mac"
---

# Color Curves for luma contrast and channel bias

The horizontal axis is input and the vertical axis is output. The diagonal leaves values unchanged.

1. Press **⌘6** and choose `Add Correction > Color Curves`. Choose `View > Single Curve` for finer placement.

2. On Luma click the midpoint to hold it. Lower a point near 25% input and raise one near 75% for an S-curve. The steeper middle expands contrast.

![Input → output · Luma · contrast / Blue · warmer shadows](./assets/diagram.svg)

3. On Blue, lowering the shadow section shifts those tones toward yellow. Add another point higher up to protect highlights.

4. Hold **⇧** while dragging to constrain movement horizontally or vertically. Hold **⌥** to fine-tune a point.

5. Enable `Preserve Luma` when altering channels to hold overall brightness. Reduce `Mix` to blend the correction back toward the original.

![Input at left and the same ramp and patches with an S-curve at right](./assets/comparison.png)
