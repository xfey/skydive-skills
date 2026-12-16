---
name: lightroom-classic-tone-curve
title: "Tone Curve regions, point anchors and RGB channels"
description: "Tone Curve maps input to output with four adjustable regions or explicit composite and channel points."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Tone Curve", "Parametric Curve", "Point Curve", "RGB"]
sources:
  - title: "How to adjust image tone and color, and work in grayscale in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "如何用Lightroom调出浓浓旅行人文风-数码摄影网"
    url: "https://www.sheying5.com/sheyinghouqi/622.html"
---

# Tone Curve regions, point anchors and RGB channels

**Develop > Tone Curve** (**D**) plots dark to light across the bottom and output brightness vertically. The diagonal preserves the input. Raising a point lightens that tone.

1. Choose **Parametric Curve**. Move the three split handles below the plot to resize Shadows, Darks, Lights and Highlights. The targeted tool lets you drag a tone on the photo.
2. Choose the composite **Point Curve**. Try **64 → 54**, **128 → 128**, **192 → 202**. The steeper middle adds contrast, while the anchor holds middle gray.

![Parametric regions · Point curve · Input → Output](./assets/controls.svg)

3. Raise the left endpoint to lift black. Lower the right endpoint to cap white. A flat segment maps several input tones to the same output and loses separation.
4. Choose Red, Green or Blue to adjust color. Lowering Blue adds yellow, lowering Red adds cyan. Right-click **Delete Control Point** or **Flatten Curve** for the current curve. Parametric adjustments remain separate.

![Linear · S curve](./assets/comparison.png)
