---
name: final-cut-pro-optical-flow
title: "Automatic Speed, Optical Flow and Smooth Slo-Mo"
description: "Choose between using captured frames and generating intermediate frames."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Optical Flow", "Rate Conform", "frame sampling"]
sources:
  - title: "Apple · Change clip speed"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-speed-ver40b00150/mac"
  - title: "Apple · Conform frame sizes and rates"
    url: "https://support.apple.com/guide/final-cut-pro/conform-frame-sizes-and-rates-ver3363b44e/mac"
  - title: "Apple · Play back slow-motion clips"
    url: "https://support.apple.com/guide/final-cut-pro/play-back-slow-motion-clips-ver5daf09b7a/mac"
  - title: "Apple · Add the Natural Motion Blur effect"
    url: "https://support.apple.com/guide/final-cut-pro/add-the-natural-motion-blur-effect-vere9e6e7891/mac"
---

# Automatic Speed, Optical Flow and Smooth Slo-Mo

At 120 fps in a 30 fps project, one captured frame per output frame gives 30 ÷ 120 = 25% speed.

1. Choose `Retime > Automatic Speed` below the viewer for one-to-one playback. A four-second take now spans sixteen seconds.

2. To keep real time across unequal frame rates, use `Video inspector > Rate Conform > Frame Sampling`. This section appears only for mismatched rates.

![One missing intermediate frame · Nearest Frame / Frame Blending / Optical Flow](./assets/diagram.svg)

3. For a slowed clip open `Retime > Video Quality`. Nearest Frame repeats frames. Frame Blending mixes neighboring frames and may leave a double edge.

4. `Better (Optical Flow)` estimates motion between frames. Render with **⌃R** and step through occlusions with **← →** to locate warped edges.

5. On Apple silicon, `Smooth Slo-Mo` selects `Best (Machine Learning)`. Use it for harder motion at the cost of longer analysis.

6. On Apple silicon in version 13, enable `Video inspector > Natural Motion Blur` to blur retimed motion. Each change to the amount slider requires rendering.
