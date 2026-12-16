---
name: lightroom-classic-point-color
title: "Point Color sampling, range limits and shifts"
description: "Point Color isolates a sampled hue, saturation and luminance interval independently of the destination color."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Point Color", "Visualize Range", "Variance", "Color Mixer"]
sources:
  - title: "Edit your images with Color Mixer tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/color-mixer.html"
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "What's New in Lightroom Classic 15.0, Mobile & Desktop (October 2025)? *** includes Classic 15.0.1 bug fixes *** | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2025-10/"
---

# Point Color sampling, range limits and shifts

**Develop > Color Mixer > Point Color** (**D**) provides an eyedropper. Click a representative pixel away from a clipped highlight or noisy shadow. Each sample creates an editable swatch.

1. Enable **Visualize Range**. Unaffected areas lose color. Narrow **Range** until nearby unwanted colors drop out, then expand its disclosure arrow.
2. Adjust Hue, Saturation and Luminance ranges separately. Inner handles bound the strongest response. Outer handles soften the transition. Narrow luminance to spare brighter versions of the same hue.

![Sample · Range + falloff · Shifted color](./assets/controls.svg)

3. Turn off the preview. **Hue Shift** rotates color, **Saturation Shift** changes purity and **Luminance Shift** changes brightness. Reduce **Variance** to bring neighboring colors closer together. Increase it to separate them.
4. Select another swatch for an independent correction. When identical colors occur elsewhere, first make a spatial mask with **Shift+W**, then use **Point Color** inside it.

![Sampled orange · Hue shift toward red](./assets/comparison.png)
