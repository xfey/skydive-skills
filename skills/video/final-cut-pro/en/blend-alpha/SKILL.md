---
name: final-cut-pro-blend-alpha
title: "Blend modes, opacity and alpha compositing"
description: "Choose a blend by its neutral value and preserve transparency for delivery."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Blend Mode", "Opacity", "alpha"]
sources:
  - title: "Apple · Use alpha channels"
    url: "https://support.apple.com/guide/final-cut-pro/use-alpha-channels-ver52cf382e/mac"
  - title: "Apple · Choose a blend mode"
    url: "https://support.apple.com/guide/final-cut-pro/choose-a-blend-mode-ver42a1361eb/mac"
  - title: "Apple · Types of blend modes"
    url: "https://support.apple.com/guide/final-cut-pro/types-of-blend-modes-ver007271c06/mac"
---

# Blend modes, opacity and alpha compositing

The upper clip supplies the blend color. The composite below supplies the base color.

1. Connect a layer with **Q**. Open `Video inspector > Compositing > Blend Mode`. Use Normal for an image already carrying an alpha channel.

2. Multiply multiplies normalized channels, leaving white neutral. Screen inverts, multiplies and inverts again, leaving black neutral.

![How the top layer affects the result · Multiply · white / Screen · black / Difference · equal](./assets/diagram.svg)

3. Difference gives black where aligned layers match. Temporarily choose it to expose offsets. Restore the intended mode afterward.

4. Reduce Opacity to mix toward the background or animate the opacity lane with **⌃V**. For transparent export hide any opaque backing and use ProRes 4444.
