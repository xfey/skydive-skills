---
name: lightroom-classic-white-balance
title: "White Balance sampling and cross-camera matching"
description: "White Balance Selector neutralizes a sampled area and exposes separate temperature and tint corrections."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["White Balance", "Temperature", "Tint", "RGB"]
sources:
  - title: "How to adjust image tone and color, and work in grayscale in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Why won't my white balance sync? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/why-wont-my-white-balance-sync/"
---

# White Balance sampling and cross-camera matching

**Develop > Basic > WB** offers **As Shot** for the recorded setting and **Auto** for an image-based estimate. Press **W** for the White Balance Selector.

1. Hover over a diffuse light gray. Avoid clipped whites and colored reflections. Enable **Show Loupe** and vary **Scale** to sample across texture or noise.

2. Click the patch. Similar R, G and B percentages indicate a neutral result. Disable **Auto Dismiss** on the toolbar for repeated samples.

![Temperature · Tint · Neutral sample](./assets/controls.svg)

3. Move **Temp** right for warmer yellow and left for cooler blue. **Tint** moves from green to magenta. Raw uses Kelvin, rendered JPEGs use a relative scale.

4. Sync a custom reading within one camera and light source. Sample each camera separately when bodies differ. **As Shot** follows each photo’s own recorded value.
