---
name: lightroom-classic-color-grading
title: "Color Grading wheels, Blending and Balance"
description: "Color Grading tints shadows, midtones and highlights separately, with controls for overlap and weighting."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Color Grading", "Blending", "Balance", "Three-Way"]
sources:
  - title: "How to adjust image tone and color, and work in grayscale in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "What's New in Lightroom Classic 16.0, Mobile & Desktop (November 2026)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2026-11/"
---

# Color Grading wheels, Blending and Balance

**Develop > Color Grading** (**D**) opens a three-way view. Select a single wheel for precise numeric values. **Global** tints the whole tonal scale.

1. Drag around the center for Hue and outward for Saturation. **Shift** locks hue while changing saturation. **Cmd** (Windows **Ctrl**) locks saturation while changing hue.
2. For a cool/warm split, try Shadows **210° / 10**, Highlights **40° / 8** and neutral midtones. The slider below each wheel adjusts that range’s luminance.

![Shadows · 210° · Midtones · 0% · Highlights · 40°](./assets/controls.svg)

3. **Blending** from 0 to 100 increases overlap. **Balance** below 0 gives shadows more weight. Positive values favor the highlight color. Recheck midtones after either change.
4. Double-click a wheel’s center to clear its saturation. In 16.0, open **Masking** (**Shift+W**), select a mask and expand **Color Grading** for a local split.

![Neutral tones · Cool shadows / warm lights](./assets/comparison.png)
