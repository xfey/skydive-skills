---
name: premiere-pro-blend-modes
title: "Opacity Blend Modes: Multiply, Screen, Overlay and Difference"
description: "Predict the effect of neutral colors and channel values when combining two layers."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["blend mode", "opacity", "Multiply", "Screen", "Difference"]
sources:
  - title: "Combine videos with blend modes in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-composites/combine-multiple-videos-or-stil-images-using-blend-modes.html"
  - title: "Blend mode options in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-composites/blend-mode-options.html"
---

# Opacity Blend Modes: Multiply, Screen, Overlay and Difference

The upper clip supplies source color S. The lower composite supplies base color B. The examples use opaque channel values from 0 to 1.

1. Overlap video tracks. Select the upper clip and press **Shift+5** for **Effect Controls > Opacity > Blend Mode**. **Normal** shows the upper image at full opacity.

2. **Multiply** computes B × S. White leaves the base unchanged and black produces black. **Screen** computes 1 − (1 − B)(1 − S). Black leaves the base unchanged.

3. **Overlay** darkens or lightens according to the base channel. A 50% gray source is neutral. **Soft Light** gives a gentler contrast change.

![Two 50% gray channels at full opacity](./assets/controls.svg)

4. **Difference** takes the absolute channel difference. Identical opaque frames give black, making residual edges useful for alignment.

5. Lower **Opacity** to mix the blended result back toward the base. Enable its stopwatch to animate blend strength while keeping the mode fixed.
