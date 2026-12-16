---
name: final-cut-pro-adjustment-clips
title: "Adjustment clip coverage and version switches"
description: "Apply one treatment across a sequence and exclude selected overlays."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11.1+"
category: video
lang: en
os: [macos]
tags: ["Adjustment Clip", "Roles", "compositing"]
sources:
  - title: "Apple · Add adjustment clips"
    url: "https://support.apple.com/guide/final-cut-pro/add-adjustment-clips-verfda63436e/mac"
  - title: "Apple · Change clip effect order"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-effect-order-ver761c7810/mac"
  - title: "Apple · Turn roles on or off"
    url: "https://support.apple.com/guide/final-cut-pro/turn-roles-on-or-off-ver5d6f2052d/mac"
  - title: "Apple · Final Cut Pro release notes"
    url: "https://support.apple.com/en-us/102825"
---

# Adjustment clip coverage and version switches

An adjustment clip processes the composite below it for the duration of its overlap.

1. In Final Cut Pro 11.1 or later mark a timeline range with **R**. Choose `Edit > Add Adjustment Clip` (**⌥A**). Trim either end to refine coverage.

2. Select the transparent clip and add a color correction with **⌘6** or drag an effect from **⌘5**. Individual source corrections feed this shared effect.

![Processing extends down the stack · Title · excluded / Adjustment Clip / Storyline](./assets/diagram.svg)

3. Place titles above the adjustment clip to preserve their colors. Move it above the titles to process them too.

4. Press **V** to compare the composite with and without the pass. For several versions assign adjustment subroles and enable the desired one in `Index > Roles`.
