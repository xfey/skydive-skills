---
name: gimp-noise-reduction
title: "Noise reduction and median filtering"
description: "Suppress fine noise without losing thin contours or repeated detail."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Noise Reduction", "Median Blur", "Strength", "Noise", "Filters"]
sources:
  - title: "GIMP 3.0 — Noise Reduction"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-noise-reduction.html"
  - title: "GIMP 3.0 — Median Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-median-blur.html"
---

# Noise reduction and median filtering

Increasing strength reduces local variation but also blurs genuine texture. Evaluate before sharpening.

`Filters > Enhance > Noise Reduction`

1. View the source at **100%** and include a smooth patch, fine texture and a high-contrast edge in the preview.
2. Start at the lowest useful strength. Increase one step at a time until random variation becomes less visible.
3. Compare the preview split at the edge. Reduce strength when narrow contours start merging.

![Random noise · Texture · Smoothed area](./assets/diagram.svg)

4. For isolated extremes try `Filters > Blur > Median Blur` with a small radius and the median percentile **50**. Larger neighborhoods remove wider features.
5. Keep denoising below sharpening in the fx list. Mask a filtered copy if textured areas require less treatment.
