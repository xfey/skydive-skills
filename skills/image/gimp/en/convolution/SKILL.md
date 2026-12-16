---
name: gimp-convolution
title: "Convolution coefficients and edge detection"
description: "Design a local sharpening or averaging kernel and handle boundaries explicitly."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Convolution Matrix", "Sobel", "Edge-Detect", "Kernel", "Filters"]
sources:
  - title: "GIMP 3.0 — Convolution Matrix"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-convolution-matrix.html"
  - title: "GIMP 3.0 — Sobel"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-edge-sobel.html"
---

# Convolution coefficients and edge detection

Each output sample sums weighted neighbors, divides by a divisor and adds an offset.

`Filters > Generic > Convolution Matrix`

1. Start with the center coefficient **1**, all others zero, divisor **1** and offset **0**. This reproduces the input.
2. For a box average set the central 3×3 cells to 1 and use divisor **9**. The weights then sum to one after division.
3. For sharpening set the center to **5** and the four axial neighbors to **−1** with divisor **1**. Keep all other cells zero.

![3 × 3 kernel · Step edge · Edge response](./assets/diagram.svg)

4. Disable automatic normalization when entering explicit divisors. Compare border handling and exclude alpha if transparency must stay fixed.
5. A zero-sum kernel emphasizes changes. Use `Filters > Edge-Detect > Sobel` for a ready-made directional edge response.
