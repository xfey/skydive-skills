---
name: final-cut-pro-spatial-conform
title: "Spatial Conform and vertical Smart Conform"
description: "Choose a scaling rule and reframe off-center content for a new aspect ratio."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Spatial Conform", "Smart Conform", "Fill"]
sources:
  - title: "Apple · Conform frame sizes and rates"
    url: "https://support.apple.com/guide/final-cut-pro/conform-frame-sizes-and-rates-ver3363b44e/mac"
  - title: "Apple · Create square or vertical versions of a project"
    url: "https://support.apple.com/guide/final-cut-pro/create-square-vertical-versions-a-project-ver8bad7adc6/mac"
  - title: "Apple · Adjust framing with Smart Conform"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-framing-with-smart-conform-ver26664d93f/mac"
---

# Spatial Conform and vertical Smart Conform

Spatial Conform establishes the starting scale. Smart Conform analyzes where to place the crop.

1. For a format variant select the project and use `Edit > Duplicate Project As`. Choose Vertical or Square. Enable Smart Conform for an initial pass.

2. On a mismatched clip open `Video inspector > Spatial Conform > Type`. Fit shows the full source with possible bars. Fill covers the frame and crops excess.

![Landscape source in a portrait frame · Fit / Fill / None · native size](./assets/diagram.svg)

3. None retains native pixel size. A 3840 × 2160 image centered in 1920 × 1080 shows half its width and height at 100% scale.

4. Run `Modify > Smart Conform` on selected shots. Press **⇧T** and correct Position if automatic framing favors the wrong region. Keyframe moving subjects.
