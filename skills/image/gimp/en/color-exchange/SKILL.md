---
name: gimp-color-exchange
title: "Color Exchange and RGB tolerances"
description: "Replace a sampled color while controlling variation independently in each channel."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Color Exchange", "Source", "RGB tolerance", "Destination", "Color"]
sources:
  - title: "GIMP 3.0 — Color Exchange"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-color-exchange.html"
  - title: "GIMP 3.0 — The “Map” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-colors-map-menu.html"
---

# Color Exchange and RGB tolerances

The three thresholds define a neighborhood around the source RGB triplet.

`Colors > Map > Color Exchange`

1. Use the source eyedropper on a representative interior pixel. Choose a destination swatch before widening the match.
2. Start with narrow thresholds to identify exact matches. Inspect both flat interiors and antialiased boundaries.
3. Increase just the red threshold if unmatched pixels differ mostly in red. Repeat for green or blue as needed.

![Source · RGB tolerance · Destination](./assets/diagram.svg)

4. Reduce the offending threshold if neighboring colors also change. Use a selection to exclude unrelated matches elsewhere.
5. Check edge pixels over the intended background. For an entire hue family with internal variation use Rotate Colors.
