---
name: gimp-shadows-highlights
title: "Shadows-Highlights radius and tonal reach"
description: "Open dark regions and restrain bright areas without flattening midtone contrast."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Shadows-Highlights", "Radius", "Compress", "Local contrast", "Color"]
sources:
  - title: "GIMP 3.0 — Shadows-Highlights"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-shadows-highlights.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-common.html"
---

# Shadows-Highlights radius and tonal reach

The correction uses local neighborhoods. Radius controls their scale and Compress limits tonal reach.

`Colors > Shadows-Highlights`

1. Increase Shadows to lift dark values. Start with Highlights at zero so each change is visible in isolation.
2. Move Highlights negative to darken light regions. Large corrections cannot rebuild missing channel detail.
3. Increase radius for broader transitions. Inspect high-contrast boundaries for bright or dark bands at actual size.

![Shadow lift · Tonal reach · Highlight rolloff](./assets/diagram.svg)

4. Raise **Compress** to confine corrections to tonal extremes. Lower it when the midtones should participate.
5. Use the separate shadow and highlight color adjustments to tame saturation shifts. Toggle preview before accepting.
