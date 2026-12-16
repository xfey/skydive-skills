---
name: lightroom-classic-detail-sharpening
title: "Sharpening Masking and manual noise reduction"
description: "Detail separates edge sharpening from luminance grain and color noise, with monochrome modifier previews."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Sharpening", "Masking", "Radius", "Noise Reduction"]
sources:
  - title: "How to retouch photos in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "Enhance fine details in raw images"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/enhance-details.html"
---

# Sharpening Masking and manual noise reduction

**Develop > Detail** is easiest to judge at 100%. Press **Cmd+Option+0** (Windows **Ctrl+Alt+0**) to zoom. Include a smooth patch and a defined edge in the preview. If using AI Denoise, apply it first.

1. **Sharpening > Amount** (0–150) increases edge contrast. Hold **Option** (Windows **Alt**) while dragging for a grayscale view. Start around 40 for a raw file.
2. **Radius** (0.5–3.0) controls edge width. Try 0.7–1.0 for fine texture. Higher **Detail** brings out finer frequencies and can also emphasize grain.

![Amount · 40 · Radius · 1.0 · Masking · 75](./assets/controls.svg)

3. **Option**-drag (Windows **Alt**-drag) **Masking**. White receives sharpening, black is protected. At 0 the whole image is white. Raise toward 100 until smooth regions turn black.
4. In **Manual Noise Reduction**, raise **Luminance** for brightness grain and **Color** for chroma speckles. Increase their Detail controls cautiously to retain texture and fine colored edges.

![Masking · 0 · Masking · 85](./assets/comparison.png)
