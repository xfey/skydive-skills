---
name: bambu-studio-overhang-speed
title: "Overhang speed bands and bridges"
description: "Read unsupported line percentages and tune complete spans separately."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Speed", "Slow down for overhang", "Overhang speed", "0 mm/s", "Bridge", "Preview"]
sources:
  - title: "Bambu Lab Wiki · Slow Down for Overhangs"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/slow-down-for-overhang"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Overhang speed bands and bridges

**Prepare → Process → Speed → Slow down for overhang** exposes **Overhang speed** ranges. Their percentages measure unsupported line width relative to the previous layer.

- A 0.4 mm wall extending 0.2 mm beyond its support has about 50% overhang. These numbers describe line overlap, unlike the angular support threshold.

- Use lower targets as overlap decreases. A value of **0 mm/s** in an overhang band keeps the wall speed without extra slowdown.

![Partial support / Bridge span](./assets/controls.svg)

- For a fully unsupported span between anchors inspect **Bridge** speed. A path classified as a bridge can bypass the partial-overhang bands.

- Compare the same layer in **Preview → Line Type** and **Speed**. If all bands look alike, check cooling slowdown and the material throughput limit.
