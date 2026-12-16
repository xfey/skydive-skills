---
name: gimp-hue-chroma
title: "Hue-Chroma and selective saturation"
description: "Choose between global LCh adjustments and editing a single hue family."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Hue-Chroma", "Hue-Saturation", "LCh", "Overlap", "Color"]
sources:
  - title: "GIMP 3.0 — Hue Chroma"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-hue-chroma.html"
  - title: "GIMP 3.0 — Hue-Saturation"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-hue-saturation.html"
---

# Hue-Chroma and selective saturation

LCh separates hue angle, chroma and lightness. Hue-Saturation also offers individual color sectors.

`Colors > Hue-Chroma`

1. Adjust Hue to rotate colors around the neutral axis. Leave it at zero for a pure intensity change.
2. Reduce Chroma to approach neutral gray. Increase it gradually while watching saturated edges for gamut clipping.
3. Use Lightness to change brightness. Compare patches of similar original brightness to detect unwanted shifts.

![Hue angle · Chroma · Lightness](./assets/diagram.svg)

4. To isolate one sector open `Colors > Hue-Saturation` and choose a color button instead of the center master control.
5. Increase Overlap to soften the transition into adjacent sectors. Use a spatial selection where the same hue must remain elsewhere.
