---
name: final-cut-pro-noise-reduction
title: "Video Noise Reduction and detail retention"
description: "Control noise and edge definition before contrast amplification."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Noise Reduction", "Sharpness", "effect order"]
sources:
  - title: "Apple · Reduce video noise"
    url: "https://support.apple.com/guide/final-cut-pro/reduce-video-noise-ver7d031487b/mac"
  - title: "Apple · Change clip effect order"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-effect-order-ver761c7810/mac"
  - title: "Apple · Manage render files"
    url: "https://support.apple.com/guide/final-cut-pro/manage-render-files-ver68a8c250/mac"
---

# Video Noise Reduction and detail retention

Noise Reduction analyzes source detail. Heavy smoothing can remove texture that sharpening cannot restore.

1. Select a shot and apply `Effects > Video > Basics > Noise Reduction` (**⌘5**). Let analysis finish before changing the amount.

2. In the Video inspector drag Noise Reduction above sharpening and contrast effects. Set viewer Zoom to 100% to expose pixel texture.

![Same edge at three settings · Source / Reduced noise / Excess smoothing](./assets/diagram.svg)

3. Increase Amount while watching flat dark areas. Adjust Sharpness separately at high-contrast edges. A bright outline indicates excess sharpening.

4. Render the selection with **⌃R**. Toggle the effect during playback to distinguish moving noise from stable fine texture.
