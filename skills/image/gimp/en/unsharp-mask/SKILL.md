---
name: gimp-unsharp-mask
title: "Unsharp Mask radius, amount and threshold"
description: "Set the width, contrast and minimum strength of edges to sharpen."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Sharpen (Unsharp Mask)", "Edge", "Contrast rims", "Threshold", "Filters"]
sources:
  - title: "GIMP 3.0 — Sharpen (Unsharp Mask)"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-unsharp-mask.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-common.html"
---

# Unsharp Mask radius, amount and threshold

Unsharp masking adds a scaled difference between the image and a blurred copy. Radius sets the scale of the difference.

`Filters > Enhance > Sharpen (Unsharp Mask)`

1. Resize to the output dimensions first. View at **100%** so the preview corresponds to final pixels.
2. Try a radius near **0.5–1.5 px** for fine detail. Larger values emphasize broader transitions.
3. Raise Amount gradually from a modest value such as **0.5**. Bright and dark rims indicate too much amount or radius.

![Edge · Contrast rims · Threshold](./assets/diagram.svg)

4. Increase Threshold until flat areas stop acquiring grain. Excessive threshold skips low-contrast details.
5. Compare with the effect eye after noise reduction. Keep Merge Filter off to retune sharpening for another output size.
