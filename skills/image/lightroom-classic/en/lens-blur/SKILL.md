---
name: lightroom-classic-lens-blur
title: "Lens Blur focal range, depth map and bokeh"
description: "Lens Blur retains a band of estimated depth in focus and softens nearer or farther areas independently of image position."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Lens Blur", "Focal Range", "Bokeh", "Visualize Depth"]
sources:
  - title: "Lens Blur in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/lens-blur.html"
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
---

# Lens Blur focal range, depth map and bokeh

**Develop > Lens Blur > Apply** generates a depth estimate. Choose **Subject Focus** for detection or **Point/Area Focus** and click or drag over the intended plane.

1. Enable **Visualize Depth**. Warm colors indicate near surfaces, cool colors distant surfaces. The light band identifies what stays sharp.
2. Move the focus range box to shift the sharp plane. Drag either end outward to include more depth. A narrow window leaves foreground and background blurred.

![Near · In focus · Far](./assets/controls.svg)

3. Set **Blur Amount** for softness and choose a **Bokeh** shape. **Boost** emphasizes bright discs. **Cat Eye** changes peripheral highlights into curved shapes.
4. Use **Brush Refinement > Focus** to recover mistakenly softened edges and **Blur** to remove sharp gaps. When syncing, choose **Focus on Subject** to re-detect each frame.

![Full depth · Narrow focus range](./assets/comparison.png)
