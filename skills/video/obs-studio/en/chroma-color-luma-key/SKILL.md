---
name: obs-studio-chroma-color-luma-key
title: "Chroma, color and luma key selection"
description: "Remove a colored backdrop, an exact graphic color or a brightness band with separate edge controls."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Chroma Key", "Color Key", "Luma Key"]
sources:
  - title: "Chroma Key Filter"
    url: "https://obsproject.com/kb/chroma-key-filter"
  - title: "Color Key Filter"
    url: "https://obsproject.com/kb/color-key-filter"
  - title: "Luma Key Filter"
    url: "https://obsproject.com/kb/luma-key-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Chroma, color and luma key selection

Right-click a source and open `Filters`. Add a key under `Effect Filters`. Removed pixels reveal lower layers in `Sources`.

1. Use `Chroma Key` for a lit screen with shading. Select `Key Color Type` or choose `Custom Color` and sample `Key Color`. Chroma comparison tolerates brightness variation.

2. Raise `Similarity (1-1000)` until most of the background disappears. `Smoothness (1-1000)` feathers the boundary. Increase `Key Color Spill Reduction (1-1000)` only for color cast on retained edges.

3. Choose `Color Key` for a flat graphic background. It compares color values more directly. High similarity can remove matching foreground details.

![Removed swatches for green chroma, one RGB value and extreme brightness levels](./assets/diagram.svg)

4. Use `Luma Key` for brightness. Raise `Luma Min` to remove dark pixels or lower `Luma Max` to remove bright ones. A 0.15–0.90 window keeps the middle range.

5. `Luma Min Smooth` and `Luma Max Smooth` soften the two cutoffs independently. A brightness key affects all hues at that level.
