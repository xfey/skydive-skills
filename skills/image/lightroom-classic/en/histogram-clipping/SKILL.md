---
name: lightroom-classic-histogram-clipping
title: "Histogram regions and Whites and Blacks clipping"
description: "Histogram regions drive five tone sliders, with separate previews for channel clipping and endpoint placement."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Histogram", "Whites", "Blacks", "Clipping"]
sources:
  - title: "How to adjust image tone and color, and work in grayscale in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "如何用Lightroom调出浓浓旅行人文风-数码摄影网"
    url: "https://www.sheying5.com/sheyinghouqi/622.html"
---

# Histogram regions and Whites and Blacks clipping

**Develop** (**D**) places the **Histogram** above **Basic**. Hover from left to right for Blacks, Shadows, Exposure, Highlights and Whites. Drag horizontally to change that region.

1. Set **Exposure** for midtones. About **+1.00** is one stop brighter. Lower **Highlights** and lift **Shadows** to reveal detail before setting endpoints.
2. Hold **Option** (Windows **Alt**) and drag **Whites** right. On the black preview, colored patches mark clipped channels and white marks all three. Back off for textured highlights.

![Blacks · Exposure · Whites](./assets/controls.svg)

3. Hold the same key and drag **Blacks** left. The preview starts white. Black pixels indicate all three channels reaching the floor. Small deep accents may be intentional.
4. Press **J** to toggle both warnings on the photo. Blue indicates clipped shadows and red clipped highlights. Each upper histogram triangle also toggles its own warning.

![Channel clipping · Warning overlay](./assets/comparison.png)
