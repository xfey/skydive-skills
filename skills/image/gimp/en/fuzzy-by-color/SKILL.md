---
name: gimp-fuzzy-by-color
title: "Contiguous and global color selection"
description: "Control color tolerance, connectivity and the source of sampled pixels."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Fuzzy Select", "By Color Select", "Threshold", "Sample merged", "Selections"]
sources:
  - title: "GIMP 3.0 — Fuzzy Selection (Magic wand)"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-fuzzy-select.html"
  - title: "GIMP 3.0 — Select By Color"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-by-color-select.html"
---

# Contiguous and global color selection

Fuzzy Select expands from one seed. By Color Select finds similar pixels across separate regions.

`Tools > Selection Tools > Fuzzy Select` · **U**

1. Click a representative pixel. Drag right or down before releasing to increase the threshold, left or up to reduce it.
2. Enable diagonal neighbors when corners should connect. Leave it off to stop growth at diagonally touching pixels.
3. Choose the comparison component in **Select by**. Hue can connect similar colors with different brightness.

![Connected · All matches · Tolerance](./assets/diagram.svg)

4. Switch to `Tools > Selection Tools > By Color Select` (**Shift+O**) to include isolated matching areas.
5. Use **Sample merged** for the visible composite or disable it to isolate the current layer. The destination layer stays selected.
