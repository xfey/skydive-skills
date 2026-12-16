---
name: gimp-levels
title: "Levels input, gamma and output limits"
description: "Remap black and white points without confusing input clipping with output compression."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Levels", "Input levels", "Output levels", "Gamma", "Histogram"]
sources:
  - title: "GIMP 3.0 — Levels"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-levels.html"
  - title: "GIMP 3.0 — Histogram Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-histogram-dialog.html"
---

# Levels input, gamma and output limits

Input endpoints set which values become black and white. Output endpoints set how dark or bright those endpoints can become.

`Colors > Levels`

1. Choose Value for a tonal adjustment or a single RGB channel to correct a cast. Inspect the histogram before moving endpoints.
2. On an 8-bit scale, input **12–240** maps 12 and below to black and 240 and above to white at the default output limits.
3. Move the middle handle left to lighten midtones and right to darken them. Gamma **1.00** leaves the normalized ramp linear.

![Histogram · Input limits · Midtone gamma](./assets/diagram.svg)

4. Set output limits such as **8–247** to lift the black floor and lower peak white. This cannot recover input clipping.
5. Use the gray eyedropper only on a known neutral area. Compare RGB channels and leave Merge Filter off for later adjustment.
