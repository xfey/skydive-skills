---
name: gimp-despeckle-fft
title: "Despeckle neighborhoods and periodic FFT noise"
description: "Distinguish local outliers from periodic patterns that require frequency-domain tools."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Despeckle", "Median", "Adaptive", "FFT", "Periodic noise"]
sources:
  - title: "GIMP 3.0 — Despeckle"
    url: "https://docs.gimp.org/3.0/en/plug-in-despeckle.html"
  - title: "GIMP 3.0 — Search and Run a Command"
    url: "https://docs.gimp.org/3.0/en/gimp-help-search-and-run.html"
---

# Despeckle neighborhoods and periodic FFT noise

Despeckle replaces outliers using neighboring samples. A Fourier transform separates repeating spatial frequencies.

`Filters > Enhance > Despeckle`

1. Select the affected area on a duplicate. Choose Median for a fixed neighborhood or Adaptive to let the radius shrink near detail.
2. Radius **1** examines **3×3** pixels. Radius **2** examines **5×5**. Start with the smallest window covering the specks.
3. Set black and white levels to exclude unwanted extremes from the sample. Recursive variants repeat the operation and can remove fine lines.

![Isolated specks · 3 × 3 median · FFT peak pair](./assets/diagram.svg)

4. Regular stripes or a screen pattern can survive median filtering. Search **/** for FFT or Fourier. Stock GIMP 3.0 has no general FFT editor.
5. With a compatible plug-in use its forward transform, attenuate matching off-center peak pairs and run its inverse transform. Preserve the central brightness component.
