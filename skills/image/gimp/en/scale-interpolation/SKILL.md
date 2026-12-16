---
name: gimp-scale-interpolation
title: "Image scaling and interpolation"
description: "Choose a resampling method and limit resizing to one layer or the whole document."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Scale Image", "NoHalo", "LoHalo", "Interpolation", "Scale Layer"]
sources:
  - title: "GIMP 3.0 — Scale Image"
    url: "https://docs.gimp.org/3.0/en/gimp-image-scale.html"
  - title: "GIMP 3.0 — Scale Layer"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-scale.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-transform.html"
---

# Image scaling and interpolation

Changing pixel dimensions resamples content. Resolution alone determines how those pixels map to physical units.

`Image > Scale Image`

1. Set units to pixels. Keep the chain linked and enter one dimension. A 50% change on both axes leaves 25% of the pixels.
2. Use `Layer > Scale Layer` for one layer. `Image > Canvas Size` changes available space without resampling.
3. Choose **None** for exact hard pixel blocks at integer multiples. Linear and Cubic interpolate neighboring values.

![Original grid · Reduced size · Pixel blocks](./assets/diagram.svg)

4. Compare **NoHalo** and **LoHalo** for detailed reductions. Inspect high-contrast transitions at 100% for ringing or lost texture.
5. Return to the full-size source for another output size. Successive reductions and enlargements compound interpolation loss.
