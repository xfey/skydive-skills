---
name: gimp-color-to-alpha
title: "Color to Alpha and fringe thresholds"
description: "Remove a background contribution while retaining intermediate edge transparency."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Color to Alpha", "Key color", "Transition", "Transparent", "Layers"]
sources:
  - title: "GIMP 3.0 — Color to Alpha…"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-color-to-alpha.html"
  - title: "GIMP 3.0 — Add Alpha Channel"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-alpha-add.html"
---

# Color to Alpha and fringe thresholds

Color to Alpha estimates how much of a chosen color each pixel contains. This can affect matching interior colors too.

`Colors > Color to Alpha`

1. Add alpha first if necessary. Pick the background color from a flat area with the dialog eyedropper.
2. Increase the transparency threshold to clear small variations around the sample. An excessive value erodes detail.
3. Lower the opacity threshold to retain more distant colors at full opacity. Leave room between thresholds for soft edges.

![Key color · Transition · Transparent](./assets/diagram.svg)

4. Preview over both a light and a dark layer. Colored rims indicate a poor sample or too narrow a transition.
5. Limit the operation with a selection if interior colors overlap the background. Save XCF and export PNG or WebP with alpha.
