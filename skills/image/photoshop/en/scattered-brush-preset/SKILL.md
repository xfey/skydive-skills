---
name: photoshop-scattered-brush-preset
title: "Custom brush presets, tip shape, Shape Dynamics and Scattering"
description: "Define a grayscale tip, control spacing and jitter, and save brush behavior in an ABR preset."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Brush Settings, Scattering, Shape Dynamics, ABR]
sources:
  - title: "Create brush tips from images in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/apply-painting-techniques/brushes-presets/create-brush-tip-image.html"
  - title: "Photoshop brush dynamics reference | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/apply-painting-techniques/fill-objects-selections-layers/brush-dynamics-settings.html"
  - title: "Create custom brushes in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/apply-painting-techniques/brushes-presets/create-brush-set-painting-options.html"
  - title: "CC2018，产品特性之画笔详解 - 设计趣事 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145690.html"
---

# Custom brush presets, tip shape, Shape Dynamics and Scattering

A brush tip records opacity. Black gives full coverage, white is transparent and gray produces partial coverage. The foreground color supplies the paint.

1. Select the tip artwork with **Feather 0 px** for hard boundaries. Choose `Edit > Define Brush Preset`. Color artwork converts to grayscale when the tip is defined.
2. Select **Brush (B)** and press **F5** for `Window > Brush Settings`. Under **Brush Tip Shape**, **Spacing** sets the interval as a percentage of tip diameter. Try **5–15%** for continuity or **85–150%** for distinct marks.
3. Under **Shape Dynamics**, **Size Jitter** varies diameter above **Minimum Diameter**. **Angle Jitter** randomizes rotation. Use **Control > Direction** for stroke-following angles or **Pen Pressure** for pressure-driven size.

![Brush stroke · Single tip, Angle and size, Both axes](./assets/diagram.svg)

4. **Scattering** spreads marks across the stroke. **Both Axes** adds variation along it. **Count** sets impressions per interval. Start at **Scatter 180%**, **Count 2**, reducing Count if marks pile up.
5. In `Window > Brushes` choose **New Brush Preset** without the foreground color. Select the preset and use **Export Selected Brushes** to save an **.abr**.

![Brush Settings · Brush Tip Shape, Shape Dynamics, Scattering](./assets/settings.svg)
