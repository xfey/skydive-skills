---
name: gimp-channel-mixer
title: "Channel Mixer coefficient matrix"
description: "Build each output color from three input contributions and preserve neutral values."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Channel Mixer", "RGB inputs", "Matrix", "Output color", "Color"]
sources:
  - title: "GIMP 3.0 — Channel Mixer"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-channel-mixer.html"
  - title: "GIMP 3.0 — The “Components” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-colors-components-menu.html"
---

# Channel Mixer coefficient matrix

Each row of the matrix produces one output channel. Coefficients of 1 on the diagonal and 0 elsewhere reproduce the input.

`Colors > Components > Channel Mixer`

1. Work in RGB. Start with the identity matrix and leave two output rows untouched to isolate the third.
2. For red output try **0.8 R + 0.2 G + 0 B**. Equal R, G and B stay neutral because the row sums to 1.
3. Swap red and blue by setting the red row to **0,0,1** and blue to **1,0,0**. Keep green at **0,1,0**.

![RGB inputs · Matrix · Output color](./assets/diagram.svg)

4. Negative terms subtract information and may push channels out of range. Inspect separate histograms for clipping.
5. Compare luminosity preservation against the unnormalized mix. Disable it when coefficients must follow the stated arithmetic exactly.
