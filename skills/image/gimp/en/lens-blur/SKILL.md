---
name: gimp-lens-blur
title: "Lens Blur radius, highlights and auxiliary input"
description: "Shape out-of-focus highlights and control blur with an auxiliary layer."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Lens Blur", "Light points", "Blur discs", "Highlight band", "Filters"]
sources:
  - title: "GIMP 3.0 — Lens Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-lens-blur.html"
  - title: "GIMP 3.0 — Focus Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-focus-blur.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/en/gimp-using-layer-effects.html"
---

# Lens Blur radius, highlights and auxiliary input

Lens Blur spreads bright points into discs. Highlight controls change which intensities receive extra emphasis.

`Filters > Blur > Lens Blur`

1. Duplicate the source when using an auxiliary image because GIMP 3.0 may require merging. Start with the auxiliary input disabled.
2. Increase radius until point highlights reach the intended size at final resolution. Check both bright edges and dark fields.
3. Drag the highlight threshold endpoints to restrict the brightness interval. Raise the highlight factor after narrowing the range.

![Light points · Blur discs · Highlight band](./assets/diagram.svg)

4. Enable the auxiliary input and choose a layer or channel for variable blur. Compare linear mask interpretation on a grayscale ramp.
5. Clip to input extents to retain original bounds. Use `Filters > Blur > Focus Blur` for an on-canvas geometric focus region.
